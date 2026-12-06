+++
title = "IsGroupMountPassengerForTarget"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupMountPassengerForTarget

Checks if the local player is a passenger of a group mount associated with the specified target character.

## Signature

```lua
IsGroupMountPassengerForTarget(*string* _characterOrDisplayName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| characterOrDisplayName | string | The name of the target character. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPassenger | bool | `true` if the local player is a passenger of the group mount associated with the target, otherwise `false`. |

## Example

```lua
local isPassengerForTarget = IsGroupMountPassengerForTarget("TargetCharacterName")
