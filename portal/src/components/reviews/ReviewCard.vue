<script setup lang="ts">
import type { FullReview, PartialReview } from '@/api/_generated'

import { computed, ref } from 'vue'

import { toast } from 'vue-sonner'

import { Pencil, Trash2 } from 'lucide-vue-next'

import { Button } from '@/components/ui/button'
import { Card, CardContent } from '@/components/ui/card'
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog'
import { Label } from '@/components/ui/label'
import { NativeSelect, NativeSelectOption } from '@/components/ui/native-select'
import { Spinner } from '@/components/ui/spinner'
import { Textarea } from '@/components/ui/textarea'

import { FullReviewStatusEnum } from '@/api/_generated'
import { useDeleteReviewMutation, useUpdateReviewMutation } from '@/api/reviews'
import { useAuthStore } from '@/stores'
import SimpleLoader from '../SimpleLoader.vue'
import Text from '../Text.vue'
import RatingStars from './RatingStars.vue'
import RatingStarsInput from './RatingStarsInput.vue'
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

const authStore = useAuthStore()

const author = computed(() => {
  if (props.variant === 'current-user') {
    return authStore.currentUser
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
  return (
    authStore.currentUser?.id && author.value?.id === authStore.currentUser.id
  )
})

function isFullReview(
  review: Props['review'],
  variant: string,
): review is FullReview {
  return variant === 'current-user'
}

const deleteReviewMutation = useDeleteReviewMutation()
const updateReviewMutation = useUpdateReviewMutation()

const showEditDialog = ref(false)
const editRating = ref(0)
const editContent = ref('')
const ratingError = ref('')
const contentError = ref('')

const handleEditClick = () => {
  if (
    props.variant === 'current-user' &&
    isFullReview(props.review, props.variant)
  ) {
    editRating.value = props.review.rating
    editContent.value = props.review.content
    ratingError.value = ''
    contentError.value = ''
    showEditDialog.value = true
  }
}

const handleSaveEdit = () => {
  if (
    props.variant !== 'current-user' ||
    !isFullReview(props.review, props.variant)
  )
    return

  // Validaciones
  ratingError.value = ''
  contentError.value = ''

  if (editRating.value < 1 || editRating.value > 5) {
    ratingError.value = 'La calificación es obligatoria'
  }

  const trimmedContent = editContent.value.trim()
  if (trimmedContent.length < 20) {
    contentError.value = 'La reseña debe tener al menos 20 caracteres'
  } else if (trimmedContent.length > 1000) {
    contentError.value = 'La reseña no puede tener más de 1000 caracteres'
  }

  if (ratingError.value || contentError.value) return

  // Actualizar la reseña
  updateReviewMutation.mutate({
    siteId: props.review.site_id,
    reviewId: String(props.review.id),
    updateReview: {
      rating: editRating.value,
      content: trimmedContent,
    },
  })

  showEditDialog.value = false
}

const handleDeleteClick = () => {
  if (
    props.variant === 'current-user' &&
    isFullReview(props.review, props.variant)
  ) {
    toast('¿Estás seguro de eliminar esta reseña?', {
      description: 'Esta acción no se puede deshacer.',
      action: {
        label: 'Eliminar',
        onClick: () => {
          deleteReviewMutation.mutate({
            siteId: props.review.site_id,
            reviewId: String(props.review.id),
          })
        },
      },
      cancel: {
        label: 'Cancelar',
        onClick: () => {},
      },
      duration: Infinity,
    })
  }
}
</script>

<template>
  <Card>
    <CardContent>
      <div class="mb-3">
        <div class="flex flex-wrap items-center justify-between gap-1 -mb-1">
          <Text class="font-semibold">
            <SimpleLoader v-if="authStore.isFetchingUser" />

            <template v-else-if="author">
              {{ author.first_name }} {{ author.last_name }}
              <Text v-if="isMe" as="span" variant="muted" class="ml-1">
                (tú)
              </Text>
            </template>

            <template v-else> Usuario desconocido </template>
          </Text>
          <div class="flex items-center gap-2">
            <Text variant="muted-sm">{{ formattedDate }}</Text>
            <div
              v-if="props.variant === 'current-user'"
              class="flex items-center gap-1"
            >
              <Button
                variant="ghost"
                size="icon-sm"
                class="h-6 w-6 text-muted-foreground hover:text-primary"
                @click="handleEditClick"
                :disabled="
                  updateReviewMutation.isPending.value ||
                  deleteReviewMutation.isPending.value
                "
              >
                <Pencil class="h-4 w-4" />
              </Button>
              <Button
                variant="ghost"
                size="icon-sm"
                class="h-6 w-6 text-muted-foreground hover:text-destructive"
                @click="handleDeleteClick"
                :disabled="
                  updateReviewMutation.isPending.value ||
                  deleteReviewMutation.isPending.value
                "
              >
                <Trash2 class="h-4 w-4" />
              </Button>
            </div>
          </div>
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

    <Dialog v-model:open="showEditDialog">
      <DialogContent>
        <DialogHeader>
          <DialogTitle>Editar reseña</DialogTitle>
          <DialogDescription>
            Actualiza tu calificación y comentario sobre este sitio histórico.
          </DialogDescription>
        </DialogHeader>

        <div class="space-y-4 py-4">
          <div class="space-y-2">
            <Label for="edit-rating">Calificación</Label>
            <div class="flex items-center gap-2">
              <div class="flex items-center gap-2">
                <NativeSelect
                  v-model="editRating"
                  id="rating"
                  :disabled="updateReviewMutation.isPending.value"
                >
                  <NativeSelectOption :value="0" disabled>0</NativeSelectOption>
                  <NativeSelectOption :value="1">1</NativeSelectOption>
                  <NativeSelectOption :value="2">2</NativeSelectOption>
                  <NativeSelectOption :value="3">3</NativeSelectOption>
                  <NativeSelectOption :value="4">4</NativeSelectOption>
                  <NativeSelectOption :value="5">5</NativeSelectOption>
                </NativeSelect>
                <RatingStarsInput
                  v-model="editRating"
                  :size="6"
                  :disabled="updateReviewMutation.isPending.value"
                />
              </div>
            </div>
            <Text variant="destructive-sm">{{ ratingError }}</Text>
          </div>

          <div class="space-y-2">
            <Label for="edit-content">Reseña</Label>
            <Textarea
              v-model="editContent"
              rows="5"
              placeholder="Cuentanos qué te pareció este sitio"
              id="edit-content"
              :disabled="updateReviewMutation.isPending.value"
            />
            <Text variant="destructive-sm">{{ contentError }}</Text>
            <Text variant="muted-sm">{{ editContent.trim().length }}/1000</Text>
          </div>
        </div>

        <DialogFooter>
          <Button
            variant="outline"
            @click="showEditDialog = false"
            :disabled="updateReviewMutation.isPending.value"
          >
            Cancelar
          </Button>
          <Button
            @click="handleSaveEdit"
            :disabled="updateReviewMutation.isPending.value"
          >
            <Spinner v-if="updateReviewMutation.isPending.value" />
            Guardar cambios
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  </Card>
</template>
