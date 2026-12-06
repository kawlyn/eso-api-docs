+++
title = "SetEncounterLogVerboseFormat"
api_version = "101051"
category = "General"
+++

# SetEncounterLogVerboseFormat

Sets the encounter log format to verbose or normal.

## Signature

```lua
SetEncounterLogVerboseFormat(*bool* _verbose_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| verbose | bool | Determines if the encounter log uses verbose format. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if IsEncounterLogVerboseFormat() then
    SetEncounterLogVerboseFormat(false)
else
    SetEncounterLogVerboseFormat(true)
end
