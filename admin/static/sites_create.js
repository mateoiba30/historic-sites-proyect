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
