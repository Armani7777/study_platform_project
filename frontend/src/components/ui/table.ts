export interface TableColumn<T = object> {
  key: keyof T & string
  label: string
  sortable?: boolean
  class?: string
}
