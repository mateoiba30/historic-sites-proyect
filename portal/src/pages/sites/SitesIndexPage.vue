<script setup lang="ts">
import SitesGrid from '@/components/sites/SitesGrid.vue'

const demoSites = [
    { id: 1, name: "Museo Histórico Nacional", coverImageUrl: "https://placehold.co/400x225/A9A9A9/FFFFFF?text=ID+1", city: "Buenos Aires", province: "CABA", rating: 4.8 },
    { id: 2, name: "Cabildo de Córdoba", coverImageUrl: "https://placehold.co/400x225/808080/FFFFFF?text=ID+2", city: "Córdoba", province: "Córdoba", rating: 4.5 },
    { id: 3, name: "Casa Histórica de Tucumán", coverImageUrl: "https://placehold.co/400x225/36454F/FFFFFF?text=ID+3", city: "San Miguel", province: "Tucumán", rating: 4.9 },
    { id: 4, name: "Estancia Jesuítica", coverImageUrl: "https://placehold.co/400x225/00008B/FFFFFF?text=ID+4", city: "Alta Gracia", province: "Córdoba", rating: null },
    { id: 5, name: "Catedral de Mar del Plata", coverImageUrl: "https://placehold.co/400x225/556B2F/FFFFFF?text=ID+5", city: "Mar del Plata", province: "Buenos Aires", rating: 4.2 },
    { id: 6, name: "Museo Histórico Nacional", coverImageUrl: "https://placehold.co/400x225/A9A9A9/FFFFFF?text=ID+6", city: "Buenos Aires", province: "CABA", rating: 4.8 },
    { id: 7, name: "Cabildo de Córdoba", coverImageUrl: "https://placehold.co/400x225/808080/FFFFFF?text=ID+7", city: "Córdoba", province: "Córdoba", rating: 4.5 },
  ]
</script>

<template>
  <SitesGrid :sites= "demoSites"/>
</template>


