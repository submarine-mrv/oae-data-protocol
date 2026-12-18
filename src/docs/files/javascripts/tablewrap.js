// Let long snake_case names in a table's first column wrap after an underscore.
document$.subscribe(function() {
  document.querySelectorAll("article table:not([class]) td:first-child").forEach(function(cell) {
    var target = cell.children.length === 1 && cell.firstElementChild.tagName === "A" ? cell.firstElementChild : cell
    if (target.children.length === 0 && target.textContent.includes("_")) {
      target.innerHTML = target.innerHTML.replace(/_/g, "_<wbr>")
    }
  })
})
