+++
title = "GetCompanionUnitTagByGroupUnitTag"
api_version = "101051"
category = "Group & Instance"
+++

# GetCompanionUnitTagByGroupUnitTag

Returns the unit tag of the companion associated with a specific group member.

## Signature

```lua
GetCompanionUnitTagByGroupUnitTag(*string* _groupUnitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| groupUnitTag | string | The unit tag of a group member. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| companionUnitTag | string:nilable | The unit tag of the companion associated with the group member, or nil if no companion is linked. |

## Example

```lua
local companionTag = GetCompanionUnitTagByGroupUnitTag("player")
