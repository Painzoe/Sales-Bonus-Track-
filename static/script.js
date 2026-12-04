const salesForm = document.querySelector("#sales-form");
const calculateButton = document.querySelector("#calculate-button");
const formStatus = document.querySelector("#form-status");

function getFormData() {
    return {
        name: salesForm.elements.name.value.trim(),
        month: salesForm.elements.month.value,
        target: salesForm.elements.target.valueAsNumber,
        total_sales: salesForm.elements.total_sales.valueAsNumber,
        returns: salesForm.elements.returns.valueAsNumber,
    };
}

salesForm.addEventListener("submit", (event) => {
    event.preventDefault();
    const data = getFormData();

    if (!data.name) {
        formStatus.textContent = "Satış danışmanının adı boş olamaz.";
        return;
    }

    formStatus.textContent = "Form bilgileri alındı. Hesaplama bağlantısı henüz hazır değil.";
});

calculateButton.disabled = false;
