// On the home page, open the first nav section (Getting Started).
document$.subscribe(function() {
  var first = document.querySelector(".md-nav--primary > .md-nav__list > .md-nav__item")
  if (first && first.classList.contains("md-nav__item--active")) {
    var toggle = document.querySelector(".md-nav--primary .md-nav__item--nested > .md-nav__toggle")
    if (toggle) toggle.checked = true
  }
})
