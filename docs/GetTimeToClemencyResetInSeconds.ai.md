+++
title = "GetTimeToClemencyResetInSeconds"
api_version = "101051"
category = "General"
+++

# GetTimeToClemencyResetInSeconds

Returns the time remaining in seconds until the Clemency ability resets.

## Signature

```lua
GetTimeToClemencyResetInSeconds()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemaining | integer | The time remaining in seconds until the Clemency ability resets. |

## Example

```lua
local clemencyTimeRemaningSeconds = GetTimeToClemencyResetInSeconds()

if clemencyTimeRemaningSeconds == 0 then
    -- Handle logic when reset is imminent
end
