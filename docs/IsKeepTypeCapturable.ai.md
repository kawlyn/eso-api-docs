+++
title = "IsKeepTypeCapturable"
api_version = "101051"
category = "General"
+++

# IsKeepTypeCapturable

Checks if a specific keep type is eligible for capture.

## Signature

```lua
IsKeepTypeCapturable(keepType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepType | KeepType | The keep type to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCapturable | bool | True if the keep type is capturable, false otherwise. |

## Example

```lua
local keepType = GetKeepType(keepId)
if IsKeepTypeCapturable(keepType) then
    -- Logic to handle capturable keep
end
