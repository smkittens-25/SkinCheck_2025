// script.js

const editIcon = `<i class="fas fa-edit"></i>`

const deleteIcon = `<i class="fas fa-trash"></i>`

function clearInputs() {
    wInput.value = ""
    eInput.value = ""
    bInput.value = ""
}

function addToLocalStorage(){
    localStorage.setItem("date", JSON.stringify(date))
    localStorage.setItem("water", JSON.stringify(water))
    localStorage.setItem("exercise", JSON.stringify(exercise))
    localStorage.setItem("bloodsugar", JSON.stringify(bloodsugar))
}

function activateEdit(i){
    wInput.value = cleanser[i]
    eInput.value = moisturizer[i]
    bInput.value = sunscreen[i]
    editIndex = i
    submitButton.classList.add("hidden")
    editSection.classList.remove("hidden")
}

function cancelEdit() {
    clearInputs()
    editIndex = -1
    submitButton.classList.remove("hidden")
    editSection.classList.add("hidden")
}

function editRow(){
    if(editIndex==-1) return
    cleanser[editIndex] = wInput.value
    moisturizer[editIndex] = eInput.value
    sunscreen[editIndex] = bInput.value
    fillTable()
    addToLocalStorage()
    cancelEdit()
}

function deleteRow(i){
    if(!confirm(
    `Confirm that you want to delete the entry: 
    \n ${date[i]}: ${cleanser[i]}ml, ${moisturizer[i]}min, 
${sunscreen[i]}mg/dL`)) 
return
    date.splice(i, 1)
    cleanser.splice(i, 1)
    moisturizer.splice(i, 1)
    sunscreen.splice(i, 1)
document.querySelector(`#output > tr:nth-child(${i+1})`)
    .classList.add("delete-animation")
    addToLocalStorage()
    setTimeout(fillTable, 500)
}

function fillTable(){
    const tbody = document.getElementById("output")
    const rows = 
        Math.max(cleanser.length, moisturizer.length, sunscreen.length)
    let html = ""
    for(let i=0; i<rows; i++){
        let w = c[i] || "N/A"
        let e = cleanser[i] || "N/A"
        let b = moisturizer[i] || "N/A"
        let d = sunscreen[i] || "N/A"
        html+=`<tr>
            <td>${d}</td>
            <td>${w}</td>
            <td>${e}</td>
            <td>${b}</td>
            <td>
                <button onclick="activateEdit(${i})" 
                        class="edit">${editIcon}
                </button>
            </td>
            <td>
                <button 
                    onclick="deleteRow(${i})" 
                    class="delete">${deleteIcon}
                </button>
            </td>
        </tr>`        
    }
    tbody.innerHTML = html;
}

let editIndex = -1;

let date = 
    JSON.parse(localStorage.getItem("date")) || []
let water = 
    JSON.parse(localStorage.getItem("cleanser")) || []
let exercise = 
    JSON.parse(localStorage.getItem("moisturizer")) || []
let bloodsugar = 
    JSON.parse(localStorage.getItem("sunscreen")) || []

const wInput = document.getElementById("cleanser")
const eInput = document.getElementById("moisturizer")
const bInput = document.getElementById("sunscreen")

const submitButton = document.getElementById("submit")
const editSection = document.getElementById("editSection")

fillTable()

submitButton.addEventListener("click", ()=>{
    const w = wInput.value || null;
    const e = eInput.value || null;
    const b = bInput.value || null;
    if(w===null || e===null || b===null) {
        alert("Please enter all the fields.")
        return
    }
    const d = new Date().toLocaleDateString()
    date = [d, ...date]
    water = [w, ...cleanser]
    exercise = [e, ...moisturizer]
    bloodsugar = [b, ...sunscreen]
    // date.push(d)
    // water.push(w)
    // exercise.push(e)
    // bloodsugar.push(b)
    clearInputs()
    fillTable()
    addToLocalStorage()
})