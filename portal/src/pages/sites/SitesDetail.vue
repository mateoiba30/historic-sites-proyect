<script setup lang="ts">
import { ref, computed, onMounted, watch, nextTick } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ArrowLeft } from 'lucide-vue-next'
import SiteGallery from '@/components/SiteGallery.vue'
import SiteHeader from '@/components/sites/SiteHeader.vue'
import SiteDescription from '@/components/sites/SiteDescription.vue'
import SiteTags from '@/components/sites/SiteTags.vue'
import SiteReviews from '@/components/sites/SiteReviews.vue'
import Text from '@/components/Text.vue'
import { Button } from '@/components/ui/button'

const route = useRoute()
const router = useRouter()

// Función para hacer scroll al inicio
const scrollToTop = () => {
  window.scrollTo({
    top: 0,
    left: 0,
    behavior: 'smooth'
  })
}

// Hacer scroll al inicio cuando se monta el componente
onMounted(() => {
  scrollToTop()
})

// Hacer scroll al inicio cuando cambia el ID del sitio
watch(() => route.params.id, () => {
  nextTick(() => {
    scrollToTop()
  })
})

// Datos ficticios de sitios (mismos que en ContentSection)
const demoSites = [
  { 
    id: 1, 
    name: "Museo Histórico Nacional", 
    coverImageUrl: "https://placehold.co/800x450/A9A9A9/FFFFFF?text=Museo+Historico+Nacional", 
    city: "Buenos Aires", 
    province: "CABA", 
    rating: 4.8,
    conservationStatus: "Bueno",
    shortDescription: "El Museo Histórico Nacional es una institución dedicada a preservar y difundir la historia de Argentina.",
    fullDescription: "El Museo Histórico Nacional es una institución dedicada a preservar y difundir la historia de Argentina. Fundado en 1889, cuenta con una extensa colección de objetos, documentos y obras de arte que narran la historia del país desde la época colonial hasta la actualidad. El edificio que lo alberga es en sí mismo un monumento histórico, ubicado en el barrio de San Telmo.",
    tags: ["Museo", "Histórico", "Cultura"],
    images: [
      "https://placehold.co/800x450/4A90E2/FFFFFF?text=Imagen+1",
      "https://placehold.co/800x450/50C878/FFFFFF?text=Imagen+2",
      "https://placehold.co/800x450/E74C3C/FFFFFF?text=Imagen+3",
      "https://placehold.co/800x450/F39C12/FFFFFF?text=Imagen+4",
      "https://placehold.co/800x450/9B59B6/FFFFFF?text=Imagen+5",
    ]
  },
  { 
    id: 2, 
    name: "Cabildo de Córdoba", 
    coverImageUrl: "https://placehold.co/800x450/808080/FFFFFF?text=Cabildo+de+Cordoba", 
    city: "Córdoba", 
    province: "Córdoba", 
    rating: 4.5,
    conservationStatus: "Regular",
    shortDescription: "El Cabildo de Córdoba es uno de los edificios históricos más importantes de la ciudad.",
    fullDescription: "El Cabildo de Córdoba es uno de los edificios históricos más importantes de la ciudad. Construido durante la época colonial, fue el centro administrativo y político de la región. Actualmente alberga el Museo Histórico de la Universidad Nacional de Córdoba y es un importante punto de referencia para entender la historia colonial argentina.",
    tags: ["Histórico", "Arquitectura", "Colonial"],
    images: [
      "https://placehold.co/800x450/4A90E2/FFFFFF?text=Imagen+1",
      "https://placehold.co/800x450/50C878/FFFFFF?text=Imagen+2",
      "https://placehold.co/800x450/E74C3C/FFFFFF?text=Imagen+3",
    ]
  },
  { 
    id: 3, 
    name: "Casa Histórica de Tucumán", 
    coverImageUrl: "https://placehold.co/800x450/36454F/FFFFFF?text=Casa+Historica+de+Tucuman", 
    city: "San Miguel", 
    province: "Tucumán", 
    rating: 4.9,
    conservationStatus: "Bueno",
    shortDescription: "La Casa Histórica de Tucumán es el lugar donde se declaró la independencia de Argentina.",
    fullDescription: "La Casa Histórica de Tucumán es el lugar donde se declaró la independencia de Argentina el 9 de julio de 1816. Este monumento histórico es uno de los más importantes del país y ha sido restaurado para preservar su valor histórico. El museo que funciona en su interior exhibe objetos y documentos relacionados con la declaración de independencia.",
    tags: ["Histórico", "Independencia", "Patrimonio"],
    images: [
      "https://placehold.co/800x450/4A90E2/FFFFFF?text=Imagen+1",
      "https://placehold.co/800x450/50C878/FFFFFF?text=Imagen+2",
    ]
  },
  { 
    id: 4, 
    name: "Estancia Jesuítica", 
    coverImageUrl: "https://placehold.co/800x450/00008B/FFFFFF?text=Estancia+Jesuitica", 
    city: "Alta Gracia", 
    province: "Córdoba", 
    rating: null,
    conservationStatus: "Regular",
    shortDescription: "Las Estancias Jesuíticas son un conjunto de establecimientos rurales construidos por la Compañía de Jesús.",
    fullDescription: "Las Estancias Jesuíticas son un conjunto de establecimientos rurales construidos por la Compañía de Jesús en la provincia de Córdoba durante los siglos XVII y XVIII. Estas estancias fueron declaradas Patrimonio de la Humanidad por la UNESCO y representan un importante legado arquitectónico y cultural de la época colonial.",
    tags: ["Jesuítico", "Patrimonio", "UNESCO"],
    images: [
      "https://placehold.co/800x450/4A90E2/FFFFFF?text=Imagen+1",
      "https://placehold.co/800x450/50C878/FFFFFF?text=Imagen+2",
      "https://placehold.co/800x450/E74C3C/FFFFFF?text=Imagen+3",
      "https://placehold.co/800x450/F39C12/FFFFFF?text=Imagen+4",
    ]
  },
  { 
    id: 5, 
    name: "Catedral de Mar del Plata", 
    coverImageUrl: "https://placehold.co/800x450/556B2F/FFFFFF?text=Catedral+de+Mar+del+Plata", 
    city: "Mar del Plata", 
    province: "Buenos Aires", 
    rating: 4.2,
    conservationStatus: "Bueno",
    shortDescription: "La Catedral de Mar del Plata es un importante templo católico de estilo neogótico.",
    fullDescription: "La Catedral de Mar del Plata es un importante templo católico de estilo neogótico construido a principios del siglo XX. Ubicada en el centro de la ciudad, es uno de los edificios más emblemáticos de Mar del Plata. Su arquitectura y sus vitrales la convierten en un atractivo turístico y religioso de gran importancia.",
    tags: ["Religioso", "Arquitectura", "Neogótico"],
    images: [
      "https://placehold.co/800x450/4A90E2/FFFFFF?text=Imagen+1",
      "https://placehold.co/800x450/50C878/FFFFFF?text=Imagen+2",
    ]
  },
]

// Obtener el ID del sitio desde la ruta
const siteId = computed(() => {
  const id = route.params.id
  if (!id) return null
  if (typeof id === 'string') {
    const parsed = parseInt(id, 10)
    return isNaN(parsed) ? null : parsed
  }
  const parsed = parseInt(id[0] || '', 10)
  return isNaN(parsed) ? null : parsed
})

// Obtener datos del sitio
const siteData = computed(() => {
  if (!siteId.value) return null
  return demoSites.find(site => site.id === siteId.value) || null
})

// Datos computados del sitio
const siteName = computed(() => siteData.value?.name || 'Sitio no encontrado')
const city = computed(() => siteData.value?.city || '')
const province = computed(() => siteData.value?.province || '')
const conservationStatus = computed(() => siteData.value?.conservationStatus || 'Regular')
const shortDescription = computed(() => siteData.value?.shortDescription || '')
const fullDescription = computed(() => siteData.value?.fullDescription || '')
const tags = computed(() => siteData.value?.tags || [])
const siteImages = computed(() => siteData.value?.images || [])

// Reseñas de ejemplo (solo aprobadas)
const reviews = ref([
  { id: 1, user: "Juan Pérez", rating: 5, date: "2024-01-15", text: "Un lugar increíble, muy bien conservado y con mucha historia. La visita guiada es excelente." },
  { id: 2, user: "María González", rating: 4, date: "2024-01-10", text: "Muy interesante, aunque me hubiera gustado que hubiera más información disponible en algunos sectores." },
  { id: 3, user: "Carlos Rodríguez", rating: 5, date: "2024-01-05", text: "Excelente experiencia. El personal es muy amable y conocedor. Definitivamente volveré." },
])

// Estado de favorito
const isFavorite = ref(false)

// Toggle favorito
const toggleFavorite = () => {
  isFavorite.value = !isFavorite.value
  // TODO: Llamar a la API para guardar/eliminar favorito
}

// Manejar nueva reseña
const handleReviewAdded = (newReview: { id: number; user: string; rating: number; date: string; text: string }) => {
  reviews.value.unshift(newReview)
  // TODO: Llamar a la API para crear la reseña
}

// Volver al listado
const goBack = () => {
  const query = route.query
  router.push({ 
    name: 'sites.index', 
    query: Object.keys(query).length > 0 ? query : undefined 
  })
}
</script>

<template>
  <div class="container mx-auto px-4 py-6 min-h-screen">
    <div class="max-w-6xl mx-auto">
      <!-- Botón Volver -->
      <Button 
        variant="ghost" 
        class="mb-4 -ml-2" 
        @click="goBack"
        aria-label="Volver al listado de sitios"
      >
        <ArrowLeft class="w-4 h-4 mr-2" />
        Volver
      </Button>

      <!-- Estado: sitio no encontrado -->
      <div v-if="!siteData" class="text-center py-12">
        <Text variant="muted">Sitio no encontrado</Text>
      </div>

      <!-- Contenido del sitio -->
      <template v-else>
        <!-- Encabezado -->
        <SiteHeader
          :name="siteName"
          :city="city"
          :province="province"
          :conservation-status="conservationStatus"
          :is-favorite="isFavorite"
          @toggle-favorite="toggleFavorite"
        />

        <!-- Galería de Imágenes -->
        <div class="mb-8">
          <SiteGallery :images="siteImages" />
        </div>

        <!-- Descripción -->
        <SiteDescription
          :short-description="shortDescription"
          :full-description="fullDescription"
        />

        <!-- Tags -->
        <SiteTags :tags="tags" />

        <!-- Calificación y Reseñas -->
        <SiteReviews
          :reviews="reviews"
          @review-added="handleReviewAdded"
        />
      </template>
    </div>
  </div>
</template>

<style scoped>
</style>