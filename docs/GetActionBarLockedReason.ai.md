+++
title = "GetActionBarLockedReason"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetActionBarLockedReason

Returns the reason why the action bar is currently locked.

## Signature

```lua
GetActionBarLockedReason()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionBarLockedReason | ActionBarLockedReason | The reason the action bar is locked. |

## Example

```lua
local lockedReason = GetActionBarLockedReason()
if lockedReason == ACTION_BAR_LOCKED_REASON_COMBAT then
    -- Handle combat lock
end
