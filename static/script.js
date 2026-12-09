const salesForm = document.querySelector("#sales-form");
const calculateButton = document.querySelector("#calculate-button");
const saveButton = document.querySelector("#save-button");
const formStatus = document.querySelector("#form-status");
const resultSection = document.querySelector("#result");
const recordsBody = document.querySelector("#records-body");
const recordsEmpty = document.querySelector("#records-empty");

const money = new Intl.NumberFormat("tr-TR", { style: "currency", currency: "TRY" });

function getFormData() {
    return {
        name: salesForm.elements.name.value.trim(),
        month: salesForm.elements.month.value,
        target: salesForm.elements.target.valueAsNumber,
        total_sales: salesForm.elements.total_sales.valueAsNumber,
        returns: salesForm.elements.returns.valueAsNumber,
    };
}

async function postJson(url, data) {
    const response = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
    });
    const body = await response.json();
    if (!response.ok) {
        throw new Error(body.error || "Beklenmeyen bir hata oluştu.");
    }
    return body;
}

function showResult(result) {
    document.querySelector("#result-net-sales").textContent = money.format(result.net_sales);
    document.querySelector("#result-achievement").textContent = `%${result.achievement}`;
    document.querySelector("#result-commission-rate").textContent = `%${result.commission_rate * 100}`;
    document.querySelector("#result-bonus").textContent = money.format(result.bonus);
    document.querySelector("#result-extra-bonus").textContent = money.format(result.extra_bonus);
    document.querySelector("#result-total-bonus").textContent = money.format(result.total_bonus);
    document.querySelector("#result-motivation").textContent = result.motivation;
    resultSection.hidden = false;
}

function showRecords(records) {
    recordsBody.replaceChildren();
    for (const record of records) {
        const row = recordsBody.insertRow();
        const cells = [
            record.name,
            record.month,
            money.format(record.net_sales),
            `%${record.achievement}`,
            money.format(record.total_bonus),
        ];
        for (const text of cells) {
            row.insertCell().textContent = text;
        }
    }
    recordsEmpty.hidden = records.length > 0;
}

async function loadRecords() {
    const response = await fetch("/api/records");
    showRecords(await response.json());
}

salesForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    try {
        showResult(await postJson("/api/calculate", getFormData()));
        formStatus.textContent = "Prim hesaplandı.";
    } catch (error) {
        formStatus.textContent = error.message;
    }
});

saveButton.addEventListener("click", async () => {
    if (!salesForm.reportValidity()) {
        return;
    }
    try {
        showResult(await postJson("/api/records", getFormData()));
        formStatus.textContent = "Kayıt eklendi.";
        await loadRecords();
    } catch (error) {
        formStatus.textContent = error.message;
    }
});

calculateButton.disabled = false;
saveButton.disabled = false;
loadRecords().catch(() => {
    formStatus.textContent = "Kayıtlar yüklenemedi.";
});
