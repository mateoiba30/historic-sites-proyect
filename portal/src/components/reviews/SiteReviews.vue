<script setup lang="ts">
import type { Site } from '@/api/_generated'

import { ref } from 'vue'

import { MessageSquare } from 'lucide-vue-next'

import { Button } from '@/components/ui/button'

import { useGetUserReviewQuery } from '@/api/reviews/queries/useGetUserReviewQuery'
import { useGoogleAuthWithRedirect } from '@/composables/useGoogleAuthWithRedirect'
import { useAuthStore } from '@/stores'
import RatingStars from '../reviews/RatingStars.vue'
import Text from '../Text.vue'
import CreateReviewCard from './CreateReviewCard.vue'
import ReviewCard from './ReviewCard.vue'
import SiteReviewsList from './SiteReviewsList.vue'

const props = defineProps<{
  site: Site
}>()

const authStore = useAuthStore()

const { isLoading, data } = useGetUserReviewQuery(props.site.id)

const { loginWithRedirectToCurrentPath } = useGoogleAuthWithRedirect()

const showReviewForm = ref(false)

function openReviewForm() {
  if (!authStore.currentUser) return void loginWithRedirectToCurrentPath()
  showReviewForm.value = true
}
</script>

<template>
  <Text variant="h2" as="h3" class="mb-3">Reseñas</Text>

  <div class="flex items-center gap-2.5 justify-between flex-wrap mb-8">
    <div class="flex gap-2.5 items-center">
      <Text as="span" class="font-bold text-5xl">{{
        site.rating_avg.toFixed(2)
      }}</Text>
      <div>
        <RatingStars :rating="site.rating_avg" />
        <Text variant="muted" v-if="site.rating_amount === 0">
          Sin reseñas
        </Text>
        <Text variant="muted" v-else-if="site.rating_amount === 1">
          1 reseña
        </Text>
        <Text variant="muted" v-else> {{ site.rating_amount }} reseñas </Text>
      </div>
    </div>

    <Button
      v-if="!data"
      @click="openReviewForm"
      class="w-full sm:w-auto"
      :disabled="isLoading || showReviewForm"
    >
      <MessageSquare />
      Escribir reseña
    </Button>
  </div>

  <CreateReviewCard
    v-if="showReviewForm && !data"
    :site
    @cancel="showReviewForm = false"
  />

  <template v-if="data">
    <Text variant="h3" as="h4" class="mb-3 mt-4">Tu reseña</Text>
    <ReviewCard :review="data" variant="current-user" />
  </template>

  <Text variant="h3" as="h4" class="mb-3 mt-6">Reseñas de otros usuarios</Text>
  <SiteReviewsList :site />
</template>
