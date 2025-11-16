<script setup lang="ts">
import { ref, computed } from 'vue'
import { Star, MessageSquare } from 'lucide-vue-next'
import Text from '@/components/Text.vue'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { useGetCurrentUserQuery, LOGIN_URL } from '@/api/auth'

interface Review {
  id: number
  user: string
  rating: number
  date: string
  text: string
}

interface Props {
  reviews: Review[]
}

const props = defineProps<Props>()

const emit = defineEmits<{
  'review-added': [review: Review]
}>()

const { data: currentUser } = useGetCurrentUserQuery()

const currentPage = ref(1)
const reviewsPerPage = 25
const totalPages = computed(() => Math.ceil(props.reviews.length / reviewsPerPage))
const paginatedReviews = computed(() => {
  const start = (currentPage.value - 1) * reviewsPerPage
  const end = start + reviewsPerPage
  return props.reviews.slice(start, end)
})

// Calcular calificación promedio
const averageRating = computed(() => {
  if (props.reviews.length === 0) return 0
  const sum = props.reviews.reduce((acc, review) => acc + review.rating, 0)
  return sum / props.reviews.length
})

const reviewCount = computed(() => props.reviews.length)

// Estados del formulario
const showReviewForm = ref(false)
const reviewRating = ref(5)
const reviewText = ref('')

// Abrir formulario de reseña
const openReviewForm = () => {
  if (!currentUser.value) {
    window.location.href = LOGIN_URL
    return
  }
  showReviewForm.value = true
}

// Cerrar formulario de reseña
const closeReviewForm = () => {
  showReviewForm.value = false
  reviewRating.value = 5
  reviewText.value = ''
}

// Enviar reseña
const submitReview = () => {
  if (reviewText.value.length < 20 || reviewText.value.length > 1000) {
    alert('La reseña debe tener entre 20 y 1000 caracteres')
    return
  }
  
  const userName = currentUser.value 
    ? `${currentUser.value.first_name} ${currentUser.value.last_name}`.trim()
    : 'Usuario'
  
  const newReview: Review = {
    id: Date.now(), // ID temporal
    user: userName,
    rating: reviewRating.value,
    date: new Date().toISOString().split('T')[0] || new Date().toLocaleDateString('es-AR'),
    text: reviewText.value
  }
  
  emit('review-added', newReview)
  closeReviewForm()
}
</script>

<template>
  <section class="mb-8">
    <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4 mb-6">
      <div class="flex items-center gap-4">
        <div class="flex items-center gap-2">
          <div class="flex items-center">
            <Star 
              v-for="i in 5" 
              :key="i"
              :class="[
                'w-5 h-5',
                i <= Math.floor(averageRating) 
                  ? 'fill-yellow-400 text-yellow-400' 
                  : i === Math.ceil(averageRating) && averageRating % 1 >= 0.5
                  ? 'fill-yellow-400/50 text-yellow-400'
                  : 'text-muted-foreground'
              ]"
            />
          </div>
          <span class="text-lg font-semibold text-foreground ml-2">
            {{ averageRating.toFixed(1) }}
          </span>
        </div>
        <Text variant="muted">
          ({{ reviewCount }} {{ reviewCount === 1 ? 'reseña' : 'reseñas' }})
        </Text>
      </div>
      <Button @click="openReviewForm" class="w-full sm:w-auto">
        <MessageSquare class="w-4 h-4 mr-2" />
        Escribir reseña
      </Button>
    </div>

    <!-- Formulario de Reseña -->
    <Card v-if="showReviewForm" class="mb-6">
      <CardHeader>
        <CardTitle>Escribir reseña</CardTitle>
      </CardHeader>
      <CardContent class="space-y-4">
        <div>
          <label class="text-sm font-medium text-foreground mb-2 block">
            Calificación
          </label>
          <div class="flex items-center gap-2">
            <button
              v-for="i in 5"
              :key="i"
              type="button"
              @click="reviewRating = i"
              :aria-label="`Calificar con ${i} estrellas`"
            >
              <Star 
                :class="[
                  'w-6 h-6 transition-colors',
                  i <= reviewRating 
                    ? 'fill-yellow-400 text-yellow-400' 
                    : 'text-muted-foreground'
                ]"
              />
            </button>
            <span class="ml-2 text-sm text-muted-foreground">
              {{ reviewRating }}/5
            </span>
          </div>
        </div>
        <div>
          <label for="review-text" class="text-sm font-medium text-foreground mb-2 block">
            Reseña (20-1000 caracteres)
          </label>
          <textarea
            id="review-text"
            v-model="reviewText"
            rows="5"
            class="w-full rounded-md border border-input bg-background px-3 py-2 text-sm text-foreground placeholder:text-muted-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring"
            :aria-label="`Escribir reseña, ${reviewText.length} caracteres`"
          />
          <p class="text-xs text-muted-foreground mt-1">
            {{ reviewText.length }}/1000 caracteres
          </p>
        </div>
        <div class="flex gap-2">
          <Button @click="submitReview" :disabled="reviewText.length < 20 || reviewText.length > 1000">
            Enviar reseña
          </Button>
          <Button variant="outline" @click="closeReviewForm">
            Cancelar
          </Button>
        </div>
      </CardContent>
    </Card>

    <!-- Listado de Reseñas -->
    <div v-if="paginatedReviews.length > 0" class="space-y-4">
      <h3 class="text-lg font-semibold text-foreground mb-4">
        Reseñas ({{ reviewCount }})
      </h3>
      <Card v-for="review in paginatedReviews" :key="review.id">
        <CardContent class="pt-6">
          <div class="flex items-start justify-between mb-2">
            <div>
              <p class="font-medium text-foreground">{{ review.user }}</p>
              <Text variant="muted-sm" class="mt-1">
                {{ new Date(review.date).toLocaleDateString('es-AR') }}
              </Text>
            </div>
            <div class="flex items-center gap-1">
              <Star 
                v-for="i in 5" 
                :key="i"
                :class="[
                  'w-4 h-4',
                  i <= review.rating 
                    ? 'fill-yellow-400 text-yellow-400' 
                    : 'text-muted-foreground'
                ]"
              />
            </div>
          </div>
          <p class="text-foreground mt-2">{{ review.text }}</p>
        </CardContent>
      </Card>

      <!-- Paginación -->
      <div v-if="totalPages > 1" class="flex items-center justify-center gap-2 mt-6">
        <Button
          variant="outline"
          size="sm"
          :disabled="currentPage === 1"
          @click="currentPage--"
          aria-label="Página anterior"
        >
          Anterior
        </Button>
        <span class="text-sm text-muted-foreground">
          Página {{ currentPage }} de {{ totalPages }}
        </span>
        <Button
          variant="outline"
          size="sm"
          :disabled="currentPage === totalPages"
          @click="currentPage++"
          aria-label="Página siguiente"
        >
          Siguiente
        </Button>
      </div>
    </div>
    <div v-else class="text-center py-8">
      <Text variant="muted">Aún no hay reseñas para este sitio.</Text>
    </div>
  </section>
</template>

