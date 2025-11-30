<script setup lang="ts">
import type { Site } from '@/api/_generated'

import { ref } from 'vue'

import { Button } from '@/components/ui/button'
import {
  Card,
  CardContent,
  CardDescription,
  CardFooter,
  CardHeader,
  CardTitle,
} from '@/components/ui/card'
import { Label } from '@/components/ui/label'
import { NativeSelect, NativeSelectOption } from '@/components/ui/native-select'
import { Spinner } from '@/components/ui/spinner'
import { Textarea } from '@/components/ui/textarea'

import { useCreateReviewMutation } from '@/api/reviews/mutations/useCreateReviewMutation'
import Text from '../Text.vue'
import RatingStarsInput from './RatingStarsInput.vue'

const props = defineProps<{
  site: Site
}>()

const emits = defineEmits(['cancel'])

const { mutateAsync, isPending } = useCreateReviewMutation()
const ratingValue = ref(0)
const reviewValue = ref('')

const ratingError = ref('')
const reviewError = ref('')

function handleSubmit() {
  if (isPending.value) return

  ratingError.value = ''
  reviewError.value = ''

  if (ratingValue.value < 1 || ratingValue.value > 5) {
    ratingError.value = 'La calificación es obligatoria'
  }

  const trimmedReview = reviewValue.value.trim()
  if (trimmedReview.length < 20) {
    reviewError.value = 'La reseña debe tener al menos 20 caracteres'
  } else if (trimmedReview.length > 1000) {
    reviewError.value = 'La reseña no puede tener más de 1000 caracteres'
  }

  if (ratingError.value || reviewError.value) return

  // Todo ok:
  mutateAsync({
    siteId: props.site.id,
    createReview: {
      rating: ratingValue.value,
      content: trimmedReview,
    },
  })
}
</script>

<template>
  <form @submit.prevent="handleSubmit">
    <Card>
      <CardHeader>
        <CardTitle>Crear reseña</CardTitle>
        <CardDescription>
          Tu reseña no será visible por otros usuarios y no se tendrá en cuenta
          para la calificación del sitio hasta que sea verificada por un
          moderador.
        </CardDescription>
      </CardHeader>

      <CardContent class="space-y-4">
        <div class="space-y-2">
          <Label for="rating">Calificación</Label>
          <div class="flex items-center gap-2">
            <NativeSelect
              v-model="ratingValue"
              id="rating"
              :disabled="isPending"
            >
              <NativeSelectOption :value="0" disabled>0</NativeSelectOption>
              <NativeSelectOption :value="1">1</NativeSelectOption>
              <NativeSelectOption :value="2">2</NativeSelectOption>
              <NativeSelectOption :value="3">3</NativeSelectOption>
              <NativeSelectOption :value="4">4</NativeSelectOption>
              <NativeSelectOption :value="5">5</NativeSelectOption>
            </NativeSelect>
            <RatingStarsInput
              v-model="ratingValue"
              :size="6"
              :disabled="isPending"
            />
          </div>
          <Text variant="destructive-sm">{{ ratingError }}</Text>
        </div>

        <div class="space-y-2">
          <Label for="review">Reseña</Label>
          <Textarea
            v-model="reviewValue"
            rows="5"
            placeholder="Cuentanos qué te pareció este sitio"
            id="review"
            :disabled="isPending"
          />
          <Text variant="destructive-sm">{{ reviewError }}</Text>
          <Text variant="muted-sm">{{ reviewValue.trim().length }}/1000</Text>
        </div>
      </CardContent>

      <CardFooter class="flex gap-2 items-center justify-end">
        <Button
          size="sm"
          variant="outline"
          @click="emits('cancel')"
          :disabled="isPending"
        >
          Cancelar
        </Button>
        <Button size="sm" type="submit" :disabled="isPending">
          <Spinner v-if="isPending" />
          Crear reseña
        </Button>
      </CardFooter>
    </Card>
  </form>
</template>
