+++
title = "GroupPromote"
api_version = "101051"
category = "Group & Instance"
+++

# GroupPromote

Promotes the specified unit to the leader of the group.

## Signature

```lua
GroupPromote(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the player to promote. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
GroupPromote("player")
