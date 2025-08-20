// script.js

// Hero section scroll button
document.addEventListener('DOMContentLoaded', function() {
    const btn = document.querySelector('.hero .btn');
    if (btn) {
        btn.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(btn.getAttribute('href'));
            target.scrollIntoView({ behavior: 'smooth' });
        });
    }
});

// Booking form advance payment alert
const bookingForm = document.getElementById('bookingForm');
if (bookingForm) {
    bookingForm.addEventListener('submit', function(e){
        const advanceRadios = document.getElementsByName('advance_paid');
        let selected = '';
        for(let radio of advanceRadios){
            if(radio.checked){
                selected = radio.value;
            }
        }
        if(selected === 'True'){
            alert('Please pay 50% advance in Cash to Admin. Booking will be confirmed after admin approval.');
        } else {
            alert('You chose to pay later. Booking will be confirmed once advance is received.');
        }
    });
}

// Simple hover effect for event cards
const cards = document.querySelectorAll('.event-card, .card, .past-card');
cards.forEach(card => {
    card.addEventListener('mouseenter', () => card.classList.add('hovered'));
    card.addEventListener('mouseleave', () => card.classList.remove('hovered'));
});
