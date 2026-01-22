
document.addEventListener("DOMContentLoaded", () => {

    document.querySelectorAll(".quantity-form").forEach(form => {
        const input = form.querySelector(".quantity-input");
        const incBtn = form.querySelector(".increment-btn");
        const decBtn = form.querySelector(".decrement-btn");

        incBtn.addEventListener("click", () => {
            let value = parseInt(input.value) || 0;
            input.value = value + 1;
        });

        decBtn.addEventListener("click", () => {
            let value = parseInt(input.value) || 0;
            if (value > 1) {
                input.value = value - 1;
            }
        });
    });

});

