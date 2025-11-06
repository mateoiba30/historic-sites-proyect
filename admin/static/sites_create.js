// ============================================================================
// Mapa
// ----------------------------------------------------------------------------

const inputLat = document.getElementById('lat')
const inputLng = document.getElementById('lng')

const map = L.map('map').setView(
    [
      inputLat.value === '' ? -34.921303 : inputLat.value,
      inputLng.value === '' ? -57.954488 : inputLng.value
    ],
    13,
);

L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
}).addTo(map);

let marker
if (inputLat.value !== '' && inputLng.value !== '') {
    marker = L.marker({lat: inputLat.value, lng: inputLng.value}).addTo(map)
}

map.addEventListener('click', (e) => {
    const lat = e.latlng.lat.toFixed(6)
    const lng = e.latlng.lng.toFixed(6)

    inputLat.value = lat
    inputLng.value = lng

    if (marker) {
        marker.setLatLng(e.latlng)
    } else {
        marker = L.marker(e.latlng).addTo(map)
    }
})

// ============================================================================
// Gestión de imágenes
// ----------------------------------------------------------------------------

const imageListContainer = document.getElementById("image-list-container");
const addImageBtn = document.getElementById("add-image-btn");
const imageFormTemplate = document.getElementById("image-form-template");

const MAX_IMAGES = 10;
const MIN_IMAGES = 1;

/**
 * Recorre todos los subformularios en el DOM y actualiza sus atributos 'name',
 * 'id' y 'for', y el valor del campo 'order'.
 * Esto asegura que Flask-WTF reciba una lista secuencial.
 */
function updateIndexesAndOrder() {
    const subforms = imageListContainer.querySelectorAll(".image-subform");

    subforms.forEach((form, index) => {
        // 1. Actualizar el valor del campo 'order'
        const orderInput = form.querySelector('input[name$="-order"]');
        if (orderInput) orderInput.value = index;

        // 2. Actualizar 'name', 'id' y 'for' de todos los elementos
        // Usamos una expresión regular para encontrar y reemplazar el índice
        // (que puede ser un número o el string "__prefix__")
        const indexRegex = /images-(\d+|__prefix__)-/;
        const newPrefix = `images-${index}-`;

        // Actualizar 'name' en inputs, textareas, selects
        form.querySelectorAll("[name]").forEach(el => {
            el.name = el.name.replace(indexRegex, newPrefix);
        });

        // Actualizar 'id' en inputs, textareas, selects
        form.querySelectorAll("[id]").forEach(el => {
            el.id = el.id.replace(indexRegex, newPrefix);
        });

        // Actualizar 'for' en labels
        form.querySelectorAll("[for]").forEach(el => {
            el.htmlFor = el.htmlFor.replace(indexRegex, newPrefix);
        });
    });

    // Habilitar/deshabilitar botones según los límites
    addImageBtn.disabled = subforms.length >= MAX_IMAGES;
    document.querySelectorAll(".remove-image-btn").forEach(btn => {
        btn.disabled = subforms.length <= MIN_IMAGES;
    });
}

/**
 * Añade un nuevo formulario de imagen clonando la plantilla.
 */
function addNewForm() {
    const subforms = imageListContainer.querySelectorAll(".image-subform");
    if (subforms.length >= MAX_IMAGES) return;

    // Clonar el contenido de la plantilla
    const newFormFragment = imageFormTemplate.content.cloneNode(true);

    // Añadir el nuevo formulario al contenedor
    imageListContainer.appendChild(newFormFragment);

    updateIndexesAndOrder();
}

/**
 * Muestra una previsualización de la imagen seleccionada.
 */
function handleImagePreview(input){
    const previewContainer = input.closest('.image-form-inputs').querySelector('.image-preview');
    if (!previewContainer) return;

    // Limpiar previsualización anterior
    previewContainer.innerHTML = "";

    const file = input.files[0];
    if (file) {
        const reader = new FileReader();

        reader.onload = (e) => {
            const img = document.createElement("img");
            img.src = e.target.result;
            img.className = 'img-fluid rounded'
            img.style.maxHeight = '12rem'
            previewContainer.appendChild(img);
        };

        reader.readAsDataURL(file);
    }
}

// --- Inicialización y Event Listeners ---

// 1. Inicializar SortableJS
new Sortable(imageListContainer, {
    animation: 150,
    handle: ".drag-handle", // Usar la manija para arrastrar
    ghostClass: "sortable-ghost", // Clase CSS para el fantasma

    // Se llama cuando se termina de arrastrar y soltar
    onEnd: () => {
        updateIndexesAndOrder();
    }
});

// 2. Listener para el botón "Añadir Imagen"
addImageBtn.addEventListener("click", addNewForm);

// 3. Listeners delegados en el contenedor (para previsualización y eliminación)
imageListContainer.addEventListener("click", (e) => {
    // Botón de eliminar
    if (e.target && e.target.classList.contains("remove-image-btn")) {
        const subforms = imageListContainer.querySelectorAll(".image-subform");
        if (subforms.length <= MIN_IMAGES) {
            alert(`Debés subir al menos ${MIN_IMAGES} imagen.`);
            return;
        }
        // Encontrar el subformulario padre y eliminarlo
        e.target.closest(".image-subform").remove();

        // Volver a indexar todo
        updateIndexesAndOrder();
    }
});

imageListContainer.addEventListener("change", (e) => {
    console.log(e.target.type)
    // Input de archivo
    if (e?.target?.type === 'file') {
        handleImagePreview(e.target);
    }
});

// 4. Ejecutar una vez al cargar la página
// (para establecer el estado inicial de los botones)
updateIndexesAndOrder();
