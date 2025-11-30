<script setup lang="ts">
import type { FullReview, Site } from '@/api/_generated'

import { computed, ref } from 'vue'

import { ArrowUpDown } from 'lucide-vue-next'

import Avatar from '@/components/ui/avatar/Avatar.vue'
import AvatarFallback from '@/components/ui/avatar/AvatarFallback.vue'
import { Button } from '@/components/ui/button'

import { useGetMyReviewsQuery } from '@/api/reviews'
import { useGetFavoriteSitesQuery } from '@/api/sites'
import ContentSection from '@/components/ContentSection.vue'
import Pagination from '@/components/Pagination.vue'
import ReviewCard from '@/components/reviews/ReviewCard.vue'
import SimpleLoader from '@/components/SimpleLoader.vue'
import Text from '@/components/Text.vue'
import { useAuthStore } from '@/stores'

const authStore = useAuthStore()
const favorites = useGetFavoriteSitesQuery({ perPage: 25, page: 1 })
const { data: reviewsData, isLoading: isLoadingReviews } =
  useGetMyReviewsQuery()

// Ordenamiento de favoritos
type FavoritesOrderType = 'asc' | 'desc'
const favoritesOrder = ref<FavoritesOrderType>('desc')

const toggleFavoritesOrder = () => {
  favoritesOrder.value = favoritesOrder.value === 'asc' ? 'desc' : 'asc'
}

const sortedFavorites = computed(() => {
  const data = favorites.data.value?.data
  if (!data) return []

  const sorted = [...data].sort((a: Site, b: Site) => {
    const dateA = new Date(a.created_at || 0).getTime()
    const dateB = new Date(b.created_at || 0).getTime()
    return favoritesOrder.value === 'asc' ? dateA - dateB : dateB - dateA
  })

  return sorted
})

// Crear un objeto compatible con UseQueryReturnType para ContentSection
const sortedData = computed(() => {
  if (!favorites.data.value) return favorites.data.value
  return {
    ...favorites.data.value,
    data: sortedFavorites.value,
  }
})

const sortedFavoritesQuery = {
  ...favorites,
  data: sortedData,
} as typeof favorites

// Ordenamiento de reviews
type ReviewsOrderType = 'asc' | 'desc'
const reviewsOrder = ref<ReviewsOrderType>('desc')

const toggleReviewsOrder = () => {
  reviewsOrder.value = reviewsOrder.value === 'asc' ? 'desc' : 'asc'
  // Resetear a la primera página al cambiar el orden
  currentPage.value = 1
}

const sortedReviews = computed(() => {
  const data = reviewsData.value?.data
  if (!data) return []

  return [...data].sort((a: FullReview, b: FullReview) => {
    const dateA = new Date(a.created_at).getTime()
    const dateB = new Date(b.created_at).getTime()
    return reviewsOrder.value === 'asc' ? dateA - dateB : dateB - dateA
  })
})

// Paginación de reviews
const currentPage = ref(1)
const reviewsPerPage = 3

const totalReviews = computed(() => sortedReviews.value.length)
const totalPages = computed(() =>
  Math.ceil(totalReviews.value / reviewsPerPage),
)

const paginatedReviews = computed(() => {
  const start = (currentPage.value - 1) * reviewsPerPage
  const end = start + reviewsPerPage
  return sortedReviews.value.slice(start, end)
})

const canGoPrevious = computed(() => currentPage.value > 1)
const canGoNext = computed(() => currentPage.value < totalPages.value)

const goToPreviousPage = () => {
  if (canGoPrevious.value) {
    currentPage.value--
  }
}

const goToNextPage = () => {
  if (canGoNext.value) {
    currentPage.value++
  }
}

const fullName = computed(() => {
  if (!authStore.currentUser) return ''
  return `${authStore.currentUser.first_name} ${authStore.currentUser.last_name}`
})

const initials = computed(() => {
  if (!authStore.currentUser) return ''
  return `${authStore.currentUser.first_name.charAt(0)}${authStore.currentUser.last_name.charAt(0)}`
})
</script>

<template>
  <div class="container mx-auto p-8">
    <div v-if="authStore.isFetchingUser" class="text-center">
      <SimpleLoader />
    </div>

    <div v-else-if="authStore.isAuthenticated && authStore.currentUser">
      <Text variant="h2" class="mb-6">Mi Perfil</Text>

      <!-- Información del perfil -->
      <div class="max-w-2xl mb-12">
        <div class="bg-card rounded-lg p-6 shadow-sm border">
          <!-- Avatar y nombre -->
          <div class="flex items-center gap-4 mb-6">
            <Avatar class="h-20 w-20 rounded-lg">
              <AvatarFallback class="rounded-lg text-2xl">
                {{ initials }}
              </AvatarFallback>
            </Avatar>
            <div>
              <h2 class="text-2xl font-semibold">{{ fullName }}</h2>
            </div>
          </div>

          <!-- Información del usuario -->
          <div class="space-y-4">
            <div>
              <h3 class="text-sm font-medium text-muted-foreground">Email</h3>
              <p class="text-base">{{ authStore.currentUser.email }}</p>
            </div>

            <div>
              <h3 class="text-sm font-medium text-muted-foreground">Nombre</h3>
              <p class="text-base">{{ authStore.currentUser.first_name }}</p>
            </div>

            <div>
              <h3 class="text-sm font-medium text-muted-foreground">
                Apellido
              </h3>
              <p class="text-base">{{ authStore.currentUser.last_name }}</p>
            </div>

            <div>
              <h3 class="text-sm font-medium text-muted-foreground">
                ID de Usuario
              </h3>
              <p class="text-base">#{{ authStore.currentUser.id }}</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Sección de favoritos -->
      <div class="max-w-6xl mb-12">
        <div class="flex items-center justify-between mb-4">
          <Text variant="h3" class="text-2xl font-semibold"
            >Mis Sitios Favoritos</Text
          >
          <Button
            variant="outline"
            size="sm"
            @click="toggleFavoritesOrder"
            class="flex items-center gap-2"
          >
            <ArrowUpDown class="h-4 w-4" />
            {{
              favoritesOrder === 'asc'
                ? 'Más antiguos primero'
                : 'Más recientes primero'
            }}
          </Button>
        </div>
        <ContentSection
          title=""
          :sites="sortedFavoritesQuery"
          :view-all-route="{
            name: 'sites.index',
            query: { filter: 'favorites' },
          }"
          empty-message="¡Aún no tienes sitios favoritos! Explora nuestros sitios históricos y marca tus favoritos con el ícono de corazón para verlos aquí."
        />
      </div>

      <!-- Sección de reseñas -->
      <div class="max-w-4xl">
        <div class="flex items-center justify-between mb-6">
          <Text variant="h3" class="text-2xl font-semibold">Mis Reseñas</Text>
          <Button
            v-if="reviewsData?.data && reviewsData.data.length > 0"
            variant="outline"
            size="sm"
            @click="toggleReviewsOrder"
            class="flex items-center gap-2"
          >
            <ArrowUpDown class="h-4 w-4" />
            {{
              reviewsOrder === 'asc'
                ? 'Más antiguas primero'
                : 'Más recientes primero'
            }}
          </Button>
        </div>

        <div v-if="isLoadingReviews" class="space-y-4">
          <div
            v-for="n in 3"
            :key="n"
            class="h-40 bg-muted/50 rounded-lg animate-pulse"
          ></div>
        </div>

        <div v-else-if="reviewsData?.data && reviewsData.data.length > 0">
          <div class="space-y-4 mb-6">
            <ReviewCard
              v-for="review in paginatedReviews"
              :key="review.id"
              :review
              variant="current-user"
            />
          </div>

          <Pagination
            :pagination="reviewsData.meta"
            @prev="goToPreviousPage"
            @next="goToNextPage"
          />
        </div>

        <div v-else class="border rounded-xl px-6 py-8 bg-card text-center">
          <Text variant="muted">
            ¡Aún no has escrito ninguna reseña! Comparte tu experiencia
            visitando sitios históricos. Tu opinión ayuda a otros exploradores a
            descubrir estos lugares increíbles.
          </Text>
        </div>
      </div>
    </div>

    <div v-else class="text-center">
      <p>Lo sentimos. No se pudo cargar la información del usuario</p>
    </div>
  </div>
</template>
