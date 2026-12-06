+++
title = "IsEncounterLogVerboseFormat"
api_version = "101051"
category = "General"
+++

# IsEncounterLogVerboseFormat

Returns a boolean indicating whether the encounter log is currently set to verbose format.

## Signature

```lua
IsEncounterLogVerboseFormat()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isVerbose | bool | Indicates if the encounter log is currently set to verbose format. |

## Example

```lua
if IsEncounterLogVerboseFormat() then
    CHAT_ROUTER:AddSystemMessage("Encounter log set to normal format.")
    SetEncounterLogVerboseFormat(false)
else
    CHAT_ROUTER:AddSystemMessage("Encounter log set to verbose format.")
end
