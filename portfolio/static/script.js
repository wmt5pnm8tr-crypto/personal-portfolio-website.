const filter = document.querySelector('#filter');
if (filter) {
  filter.addEventListener('change', () => {
    document.querySelectorAll('.project-card').forEach(card => {
      card.hidden = filter.value !== 'all' && card.dataset.kind !== filter.value;
    });
  });
}
const printButton = document.querySelector('#print-resume');
if (printButton) printButton.addEventListener('click', () => window.print());
