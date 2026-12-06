+++
title = "GetNumLockpicksLeft"
api_version = "101051"
category = "General"
+++

# GetNumLockpicksLeft

Returns the number of lockpicks remaining for the current lockpicking attempt.

## Signature

```lua
GetNumLockpicksLeft()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| picksLeft | integer | The number of lockpicks remaining. |

## Example

```lua
local remaining = GetNumLockpicksLeft()
print("Lockpicks remaining: " .. remaining)
