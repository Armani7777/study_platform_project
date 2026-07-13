import { onMounted, ref, type Ref } from 'vue'
import type { Paginated } from '@/types'

export function useResourceList<T>(
  loader: (search: string) => Promise<Paginated<T>>,
) {
  const rows = ref([]) as Ref<T[]>
  const loading = ref(true)
  const search = ref('')
  const error = ref<string | null>(null)

  async function load(nextSearch = search.value) {
    loading.value = true
    error.value = null
    try {
      const data = await loader(nextSearch)
      rows.value = data.results
    } catch (e) {
      error.value = e instanceof Error ? e.message : 'Failed to load data'
      rows.value = []
    } finally {
      loading.value = false
    }
  }

  function onSearch(value: string) {
    search.value = value
    void load(value)
  }

  onMounted(() => {
    void load()
  })

  return { rows, loading, error, search, load, onSearch }
}
