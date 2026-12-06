+++
title = "GetCurrentVeterancySeasonTimeRemainingS"
api_version = "101051"
category = "General"
+++

# GetCurrentVeterancySeasonTimeRemainingS

Returns the remaining time of the current veteranancy season in seconds.

## Signature

```lua
GetCurrentVeterancySeasonTimeRemainingS()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingS | integer | The remaining time of the current veteranancy season in seconds. |

## Example

```lua
local timeRemainingSeconds = GetCurrentVeterancySeasonTimeRemainingS()
if timeRemainingSeconds > 0 then
    print("Season time remaining: " .. timeRemainingSeconds .. " seconds")
end
