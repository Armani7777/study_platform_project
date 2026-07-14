<script setup lang="ts" generic="T extends { id: number }">
import { computed, reactive, ref } from 'vue'
import { useI18n } from 'vue-i18n'
import AppButton from '@/components/ui/AppButton.vue'
import AppConfirmDialog from '@/components/ui/AppConfirmDialog.vue'
import AppModal from '@/components/ui/AppModal.vue'
import AppPageHeader from '@/components/ui/AppPageHeader.vue'
import AppTable from '@/components/ui/AppTable.vue'
import type { TableColumn } from '@/components/ui/table'
import { useResourceList } from '@/composables/useResourceList'
import type { Paginated } from '@/types'

const { t } = useI18n()

const props = withDefaults(
  defineProps<{
    title: string
    description: string
    breadcrumbs: { label: string; to?: string }[]
    columns: TableColumn<T>[]
    loader: (search: string) => Promise<Paginated<T>>
    searchPlaceholder?: string
    actionLabel?: string
    createHint?: string
    emptyForm?: () => object
    rowToForm?: (row: T) => object
    getRowLabel?: (row: T) => string
    create?: (payload: Record<string, unknown>) => Promise<unknown>
    update?: (id: number, payload: Record<string, unknown>) => Promise<unknown>
    remove?: (id: number) => Promise<unknown>
  }>(),
  {
    emptyForm: () => ({}),
  },
)

const createOpen = ref(false)
const confirmOpen = ref(false)
const saving = ref(false)
const deleting = ref(false)
const formError = ref<string | null>(null)
const editingId = ref<number | null>(null)
const pendingDelete = ref<T | null>(null)
const form = reactive<Record<string, unknown>>({})

const { rows, loading, load, onSearch } = useResourceList(props.loader)

const isEdit = computed(() => editingId.value !== null)
const modalTitle = computed(() => {
  if (!props.actionLabel) return ''
  if (isEdit.value) return t('common.editRecord')
  return props.actionLabel
})

const canMutate = computed(() => Boolean(props.create && props.update && props.remove))

function resetForm(values?: object) {
  Object.keys(form).forEach((key) => delete form[key])
  Object.assign(form, values ?? props.emptyForm())
}

function openCreate() {
  editingId.value = null
  formError.value = null
  resetForm()
  createOpen.value = true
}

function openEdit(row: T) {
  editingId.value = row.id
  formError.value = null
  resetForm(props.rowToForm ? props.rowToForm(row) : { ...row })
  createOpen.value = true
}

function openDelete(row: T) {
  pendingDelete.value = row
  confirmOpen.value = true
}

async function submitForm() {
  if (!props.create || !props.update) return
  saving.value = true
  formError.value = null
  try {
    const payload = { ...form }
    if (editingId.value === null) {
      await props.create(payload)
    } else {
      await props.update(editingId.value, payload)
    }
    createOpen.value = false
    await load()
  } catch (e) {
    formError.value = e instanceof Error ? e.message : t('common.saveFailed')
  } finally {
    saving.value = false
  }
}

async function confirmDelete() {
  if (!props.remove || !pendingDelete.value) return
  deleting.value = true
  try {
    await props.remove(pendingDelete.value.id)
    confirmOpen.value = false
    pendingDelete.value = null
    await load()
  } catch (e) {
    formError.value = e instanceof Error ? e.message : t('common.deleteFailed')
    confirmOpen.value = false
  } finally {
    deleting.value = false
  }
}
</script>

<template>
  <div>
    <AppPageHeader :title="title" :description="description" :breadcrumbs="breadcrumbs">
      <template v-if="actionLabel && canMutate" #actions>
        <AppButton :label="actionLabel" icon="pi pi-plus" @click="openCreate" />
      </template>
      <template v-else-if="actionLabel" #actions>
        <AppButton :label="actionLabel" icon="pi pi-plus" @click="createOpen = true" />
      </template>
    </AppPageHeader>

    <AppTable
      :columns="columns"
      :rows="rows"
      :loading="loading"
      :search-placeholder="searchPlaceholder || t('common.search')"
      @search="onSearch"
    >
      <template v-if="canMutate" #actions="{ row }">
        <div class="flex justify-end gap-1">
          <AppButton
            :label="t('common.edit')"
            variant="ghost"
            size="sm"
            icon="pi pi-pencil"
            @click="openEdit(row as T)"
          />
          <AppButton
            :label="t('common.delete')"
            variant="ghost"
            size="sm"
            icon="pi pi-trash"
            @click="openDelete(row as T)"
          />
        </div>
      </template>
    </AppTable>

    <AppModal
      v-if="actionLabel"
      :open="createOpen"
      :title="canMutate ? modalTitle : actionLabel"
      :description="
        canMutate
          ? isEdit
            ? t('common.updateFields')
            : createHint || t('common.fillFields')
          : createHint || t('common.formApiHint')
      "
      @close="createOpen = false"
    >
      <form v-if="canMutate" class="flex flex-col gap-5" @submit.prevent="submitForm">
        <slot name="form" :form="form" :is-edit="isEdit" />
        <p v-if="formError" class="text-sm text-red-600">{{ formError }}</p>
      </form>
      <p v-else class="text-sm text-surface-500">
        {{ t('common.formApiBody') }}
      </p>
      <template #footer>
        <template v-if="canMutate">
          <AppButton :label="t('common.cancel')" variant="secondary" @click="createOpen = false" />
          <AppButton
            :label="isEdit ? t('common.save') : t('common.create')"
            :loading="saving"
            @click="submitForm"
          />
        </template>
        <AppButton v-else :label="t('common.close')" variant="secondary" @click="createOpen = false" />
      </template>
    </AppModal>

    <AppConfirmDialog
      :open="confirmOpen"
      :title="t('common.deleteRecord')"
      :message="
        pendingDelete && getRowLabel
          ? t('common.deleteNamed', { name: getRowLabel(pendingDelete as T) })
          : t('common.deleteGeneric')
      "
      :confirm-label="t('common.delete')"
      :loading="deleting"
      @close="confirmOpen = false"
      @confirm="confirmDelete"
    />
  </div>
</template>
