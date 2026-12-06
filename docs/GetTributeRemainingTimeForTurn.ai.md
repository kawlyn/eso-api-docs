+++
title = "GetTributeRemainingTimeForTurn"
api_version = "101051"
category = "General"
+++

# GetTributeRemainingTimeForTurn

Returns the remaining time for the current Tribute turn in milliseconds, or `nil` if no time remains.

## Signature

```lua
GetTributeRemainingTimeForTurn()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingMs | integer:nilable | The remaining time for the current Tribute turn in milliseconds, or `nil` if no time remains. |

## Example

```lua
local timeLeftMs = GetTributeRemainingTimeForTurn()
if timeLeftMs then
    print("Time remaining: " .. timeLeftMs .. "ms")
end
