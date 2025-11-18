<script setup lang="ts">
import { ref, onMounted, watch, nextTick } from 'vue'
import { useRoute } from 'vue-router'
import SiteGallery from '@/components/SiteGallery.vue'
import SiteHeader from '@/components/sites/SiteHeader.vue'
import SiteDescription from '@/components/sites/SiteDescription.vue'
import SiteTags from '@/components/sites/SiteTags.vue'
import SiteReviews from '@/components/sites/SiteReviews.vue'
import Text from '@/components/Text.vue'
import { useGetSiteById } from '@/api/sites/queries/useGetSiteByIdQuery'
import { Spinner } from '@/components/ui/spinner'

const route = useRoute()

const siteId = parseInt(route.params.siteId as string, 10)

const { data, isLoading, error, isError } = useGetSiteById(siteId)

// Función para hacer scroll al inicio
function scrollToTop() {
  window.scrollTo({
    top: 0,
    left: 0,
    behavior: 'smooth',
  })
}

// Hacer scroll al inicio cuando se monta el componente
onMounted(() => {
  scrollToTop()
})

// Hacer scroll al inicio cuando cambia el ID del sitio
watch(
  () => route.params.id,
  () => {
    nextTick(() => {
      scrollToTop()
    })
  },
)

// Reseñas de ejemplo (solo aprobadas)
const reviews = ref([
  {
    id: 1,
    user: 'Juan Pérez',
    rating: 5,
    date: '2024-01-15',
    text: 'Un lugar increíble, muy bien conservado y con mucha historia. La visita guiada es excelente.',
  },
  {
    id: 2,
    user: 'María González',
    rating: 4,
    date: '2024-01-10',
    text: 'Muy interesante, aunque me hubiera gustado que hubiera más información disponible en algunos sectores.',
  },
  {
    id: 3,
    user: 'Carlos Rodríguez',
    rating: 5,
    date: '2024-01-05',
    text: 'Excelente experiencia. El personal es muy amable y conocedor. Definitivamente volveré.',
  },
])

// Estado de favorito
const isFavorite = ref(false)

// Toggle favorito
const toggleFavorite = () => {
  isFavorite.value = !isFavorite.value
  // TODO: Llamar a la API para guardar/eliminar favorito
}

// Manejar nueva reseña
const handleReviewAdded = (newReview: {
  id: number
  user: string
  rating: number
  date: string
  text: string
}) => {
  reviews.value.unshift(newReview)
  // TODO: Llamar a la API para crear la reseña
}
</script>

<template>
  <div class="container mx-auto px-4 py-6 min-h-screen">
    <div class="max-w-6xl mx-auto">
      <!-- Cargando -->
      <div v-if="isLoading" class="flex justify-center items-center gap-2 flex-row py-12">
        <Spinner />
        <Text variant="muted">Cargando...</Text>
      </div>

      <!-- Estado: sitio no encontrado -->
      <div v-else-if="isError || !data" class="text-center py-12">
        {{ error?.name }}
        <Text variant="muted">{{ error?.message ?? 'Ocurrión un error' }}</Text>
      </div>

      <!-- Contenido del sitio -->
      <template v-else>
        <!-- Encabezado -->
        <SiteHeader
          :name="data.name"
          :city="data.city"
          :province="data.province"
          :conservation-status="data.conservation_status"
          :is-favorite="isFavorite"
          @toggle-favorite="toggleFavorite"
        />

        <!-- Galería de Imágenes -->
        <div class="mb-8">
          <SiteGallery :images="data.images" />
        </div>

        <!-- Descripción -->
        <SiteDescription
          :short-description="data.short_description"
          :full-description="data.full_description"
        />

        <!-- Tags -->
        <SiteTags :tags="data.tags" />

        <!-- Calificación y Reseñas -->
        <SiteReviews :reviews="reviews" @review-added="handleReviewAdded" />
      </template>
    </div>
  </div>
</template>
