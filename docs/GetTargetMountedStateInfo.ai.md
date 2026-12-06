+++
title = "GetTargetMountedStateInfo"
api_version = "101051"
category = "General"
+++

# GetTargetMountedStateInfo

Returns information about the mount state of a specified character, including whether they are riding a group mount and if there is an available passenger slot.

## Signature

```lua
GetTargetMountedStateInfo(*string* _characterOrDisplayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| characterOrDisplayName | string | The name of the character or display name to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mountedState | [MountedState|#MountedState] | The current mounted state of the target. |
| isRidingGroupMount | bool | True if the target is riding a group mount. |
| hasFreePassengerSlot | bool | True if the target's mount has an available passenger slot. |

## Example

```lua
local characterNameRaw = "PlayerName"
local mountedState, isRidingGroupMount, hasFreePassengerSlot = GetTargetMountedStateInfo(characterNameRaw)
