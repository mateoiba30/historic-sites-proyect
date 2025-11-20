<script setup lang="ts">
import { computed } from 'vue'
import { FullReviewStatusEnum, type FullReview, type PartialReview } from '@/api/_generated'
import { Card, CardContent } from '@/components/ui/card'
import Text from '../Text.vue'
import RatingStars from './RatingStars.vue'
import { useGetCurrentUserQuery } from '@/api/auth'
import SimpleLoader from '../SimpleLoader.vue'
import ReviewStatusBadge from './ReviewStatusBadge.vue'

interface UserReviewCard {
  variant: 'current-user'
  review: FullReview
}

interface PartialReviewCard {
  variant?: 'partial'
  review: PartialReview
}

type Props = UserReviewCard | PartialReviewCard

const props = withDefaults(defineProps<Props>(), {
  variant: 'partial',
})

const { data: currentUser, isLoading } = useGetCurrentUserQuery()

const author = computed(() => {
  if (props.variant === 'current-user') {
    return currentUser.value
  }
  return props.review.user
})

const formattedDate = computed(() => {
  return new Date(props.review.created_at).toLocaleDateString('es-AR', {
    year: 'numeric',
    month: '2-digit',
    day: 'numeric',
  })
})

const isMe = computed(() => {
  if (props.variant === 'current-user') return true
  return currentUser.value?.id && author.value?.id === currentUser.value.id
})

function isFullReview(review: Props['review'], variant: string): review is FullReview {
  return variant === 'current-user'
}
</script>

<template>
  <Card>
    <CardContent>
      <div class="mb-3">
        <div class="flex flex-wrap items-center justify-between gap-1 -mb-1">
          <Text class="font-semibold">
            <SimpleLoader v-if="isLoading" />

            <template v-else-if="author">
              {{ author.first_name }} {{ author.last_name }}
              <Text v-if="isMe" as="span" variant="muted" class="ml-1"> (tú) </Text>
            </template>

            <template v-else> Usuario desconocido </template>
          </Text>
          <Text variant="muted-sm">{{ formattedDate }}</Text>
        </div>
        <div class="flex flex-wrap items-center justify-between gap-1">
          <RatingStars :rating="review.rating" :size="4" />
          <ReviewStatusBadge
            v-if="isFullReview(review, variant)"
            :status="review.status"
            class="mt-1"
          />
        </div>
      </div>

      <div
        v-if="
          isFullReview(review, variant) &&
          review.status === FullReviewStatusEnum.Rejected &&
          review.rejection_reason
        "
        class="px-3 py-2 mb-4 rounded-sm text-sm font-medium border bg-red-500/20 text-red-700 dark:text-red-400 border-red-500/50"
      >
        <Text class="font-bold mb-0.5">Motivo del rechazo</Text>
        <Text>{{ review.rejection_reason }}</Text>
      </div>

      <Text>{{ review.content }}</Text>
    </CardContent>
  </Card>
</template>
