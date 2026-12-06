+++
title = "IsTimedActivitySystemAvailable"
api_version = "101051"
category = "General"
+++

# IsTimedActivitySystemAvailable

Checks if the timed activity system is currently available.

## Signature

```lua
IsTimedActivitySystemAvailable()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| available | bool | True if the timed activity system is available, false otherwise. |

## Example

```lua
if IsTimedActivitySystemAvailable() then
    -- Logic to handle available system
end
