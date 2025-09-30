const map = L.map('map').setView([-34.921303, -57.954488], 13);

L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>'
}).addTo(map);

const mapElement = document.getElementById('map')
const inputLat = document.getElementById('lat')
const inputLng = document.getElementById('lng')
let marker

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
