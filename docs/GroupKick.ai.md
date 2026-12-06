+++
title = "GroupKick"
api_version = "101051"
category = "Group & Instance"
+++

# GroupKick

Kicks a player from the current group.

## Signature

```lua
GroupKick(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the player to kick. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
GroupKick(self.socialData.unitTag)
