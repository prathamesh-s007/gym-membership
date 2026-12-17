(function () {
    "document" === typeof document && document.addEventListener("DOMContentLoaded", function () {
        var nativeSelect = document.querySelector('select[name="membership"]');
        if (!nativeSelect) return;

        nativeSelect.classList.add("membership-native-select");

        var wrapper = document.createElement("div");
        wrapper.className = "membership-dropdown";

        var trigger = document.createElement("button");
        trigger.type = "button";
        trigger.className = "membership-trigger";
        trigger.setAttribute("role", "combobox");
        trigger.setAttribute("aria-haspopup", "listbox");
        trigger.setAttribute("aria-expanded", "false");
        trigger.setAttribute("aria-labelledby", nativeSelect.id ? nativeSelect.id + "-label" : "");

        var triggerLabel = document.createElement("span");
        triggerLabel.className = "membership-trigger-label";
        var chevron = document.createElement("span");
        chevron.className = "membership-trigger-chevron";
        chevron.setAttribute("aria-hidden", "true");
        trigger.append(triggerLabel, chevron);

        var list = document.createElement("ul");
        list.className = "membership-list";
        list.setAttribute("role", "listbox");
        list.hidden = true;

        nativeSelect.parentNode.insertBefore(wrapper, nativeSelect);
        wrapper.append(nativeSelect, trigger, list);

        var label = nativeSelect.parentNode.querySelector('label[for="' + nativeSelect.id + '"]');
        if (label) {
            label.id = nativeSelect.id + "-label";
        }

        var options = Array.from(nativeSelect.options);
        var highlightedIndex = -1;

        function syncSelected() {
            var selected = nativeSelect.options[nativeSelect.selectedIndex];
            triggerLabel.textContent = selected && selected.value
                ? selected.text
                : "Choose a membership plan";

            Array.from(list.children).forEach(function (item) {
                item.classList.toggle("is-selected", item.dataset.value === nativeSelect.value);
                item.setAttribute("aria-selected", item.dataset.value === nativeSelect.value ? "true" : "false");
            });
        }

        options.forEach(function (option) {
            if (!option.value) return;
            var item = document.createElement("li");
            item.className = "membership-option";
            item.dataset.value = option.value;
            item.setAttribute("role", "option");
            item.textContent = option.text;

            item.addEventListener("mouseenter", function () {
                highlight(Array.from(list.children).indexOf(item));
            });
            item.addEventListener("click", function () {
                selectOption(item);
            });
            list.appendChild(item);
        });

        function openList() {
            list.hidden = false;
            wrapper.classList.add("open");
            trigger.setAttribute("aria-expanded", "true");
            var selectedIndex = Array.from(list.children).findIndex(function (item) {
                return item.dataset.value === nativeSelect.value;
            });
            highlight(selectedIndex >= 0 ? selectedIndex : 0);
        }

        function closeList(returnFocus) {
            list.hidden = true;
            wrapper.classList.remove("open");
            trigger.setAttribute("aria-expanded", "false");
            highlightedIndex = -1;
            Array.from(list.children).forEach(function (item) {
                item.classList.remove("is-highlighted");
            });
            if (returnFocus) trigger.focus();
        }

        function highlight(index) {
            var items = Array.from(list.children);
            if (!items.length) return;
            highlightedIndex = (index + items.length) % items.length;
            items.forEach(function (item, itemIndex) {
                item.classList.toggle("is-highlighted", itemIndex === highlightedIndex);
            });
            items[highlightedIndex].scrollIntoView({ block: "nearest" });
        }

        function selectOption(item) {
            nativeSelect.value = item.dataset.value;
            nativeSelect.dispatchEvent(new Event("change", { bubbles: true }));
            syncSelected();
            closeList(true);
        }

        trigger.addEventListener("click", function () {
            list.hidden ? openList() : closeList(false);
        });

        trigger.addEventListener("keydown", function (event) {
            if (event.key === "ArrowDown" || event.key === "ArrowUp") {
                event.preventDefault();
                if (list.hidden) openList();
                highlight(highlightedIndex + (event.key === "ArrowDown" ? 1 : -1));
            } else if (event.key === "Enter" || event.key === " ") {
                event.preventDefault();
                if (list.hidden) openList();
                else if (highlightedIndex >= 0) selectOption(list.children[highlightedIndex]);
            } else if (event.key === "Escape") {
                event.preventDefault();
                closeList(true);
            } else if (event.key === "Home" || event.key === "End") {
                event.preventDefault();
                if (list.hidden) openList();
                highlight(event.key === "Home" ? 0 : list.children.length - 1);
            }
        });

        document.addEventListener("click", function (event) {
            if (!wrapper.contains(event.target) && !list.hidden) closeList(false);
        });

        nativeSelect.addEventListener("change", syncSelected);
        syncSelected();
    });
})();
