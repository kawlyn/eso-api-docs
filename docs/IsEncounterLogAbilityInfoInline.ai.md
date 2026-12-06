+++
title = "IsEncounterLogAbilityInfoInline"
api_version = "101051"
category = "General"
+++

# IsEncounterLogAbilityInfoInline

Checks if encounter log ability info is displayed inline.

## Signature

```lua
IsEncounterLogAbilityInfoInline()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInline | bool | Returns true if ability info is displayed inline, false otherwise. |

## Example

```lua
if IsEncounterLogAbilityInfoInline() then
    CHAT_ROUTER:AddSystemMessage("Encounter log ability info set to separate format.")
    SetEncounterLogAbilityInfoInline(false)
else
    CHAT_ROUTER:AddSystemMessage("Encounter log ability info set to inline format.")
end
