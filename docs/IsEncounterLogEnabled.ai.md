+++
title = "IsEncounterLogEnabled"
api_version = "101051"
category = "General"
+++

# IsEncounterLogEnabled

Checks whether the encounter log feature is currently enabled.

## Signature

```lua
IsEncounterLogEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEnabled | bool | True if the encounter log is enabled, false otherwise. |

## Example

```lua
if IsEncounterLogEnabled() then
    CHAT_ROUTER:AddSystemMessage("Encounter log is currently enabled.")
else
    CHAT_ROUTER:AddSystemMessage("Encounter log is currently disabled.")
end
