import CustomSelect from "../CustomSelect/CustomSelect"

export type Audience = "student" | "self_employed" | "startup"

export const audienceOptions: Array<{ value: Audience, label: string }> = [
  { value: "student", label: "Предприниматель-студент" },
  { value: "self_employed", label: "Самозанятый" },
  { value: "startup", label: "Стартапер" },
]

export function audienceLabel(value: Audience) {
  return audienceOptions.find((item) => item.value === value)?.label ?? audienceOptions[0].label
}

export default function AudienceSelect({
  value,
  onChange,
  disabled = false,
  id = "audience",
  label = "Ваша аудитория",
}: {
  value: Audience
  onChange: (value: Audience) => void
  disabled?: boolean
  id?: string
  label?: string
}) {
  return (
    <CustomSelect
      id={id}
      label={label}
      value={value}
      disabled={disabled}
      options={audienceOptions.map((option) => ({ id: option.value, label: option.label }))}
      onChange={(selectedValue) => onChange(selectedValue as Audience)}
    />
  )
}
