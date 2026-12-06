+++
title = "SetEncounterLogAbilityInfoInline"
api_version = "101051"
category = "General"
+++

# SetEncounterLogAbilityInfoInline

Sets whether ability info in the encounter log is displayed inline or separately.

## Signature

```lua
SetEncounterLogAbilityInfoInline(bool isInline)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| isInline | bool | Determines if ability info in the encounter log is displayed inline or separately. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if IsEncounterLogAbilityInfoInline() then
    SetEncounterLogAbilityInfoInline(false)
else
    SetEncounterLogAbilityInfoInline(true)
end
