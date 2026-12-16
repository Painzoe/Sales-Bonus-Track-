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

const saveButton = document.querySelector("#save");
const progress = document.querySelector("progress");

function showResult(result) {
    for (const key of ["net_sales", "bonus", "extra_bonus", "total_bonus"]) {
        document.getElementById(key).textContent = result[key].toLocaleString("tr-TR") + " TL";
    }
    document.querySelector("#achievement").textContent = "%" + result.achievement;
    document.querySelector("#commission_rate").textContent = "%" + (result.commission_rate * 100);
    progress.value = result.achievement;
}

async function sendData(url) {
    calculateButton.disabled = true;
    saveButton.disabled = true;
    const data = JSON.stringify(getFormData());
    try {
        const response = await fetch(url, {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: data
        });
        const result = await response.json();
        if (data !== JSON.stringify(getFormData())) return;

        if (!response.ok) {
            formStatus.textContent = result.error;
        } else if (url === "/api/calculate") {
            showResult(result);
            formStatus.textContent = "Prim hesaplandı.";
            saveButton.disabled = false;
        } else {
            formStatus.textContent = "Kayıt oluşturuldu.";
        }
    } catch {
        formStatus.textContent = "Sunucuya ulaşılamadı.";
    } finally {
        calculateButton.disabled = false;
    }
}

salesForm.onsubmit = event => {
    event.preventDefault();
    sendData("/api/calculate");
};

salesForm.oninput = () => {
    saveButton.disabled = true;
    formStatus.textContent = "";
    progress.value = 0;
    document.querySelectorAll("dd, #achievement").forEach(item => item.textContent = "—");
};

saveButton.onclick = () => sendData("/api/records");
calculateButton.disabled = false;
