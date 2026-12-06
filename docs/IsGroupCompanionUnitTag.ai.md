+++
title = "IsGroupCompanionUnitTag"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupCompanionUnitTag

Checks if the provided unit tag belongs to a group companion.

## Signature

```lua
IsGroupCompanionUnitTag(*string* _unitTag_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGroupCompanionUnitTag | bool | True if the unit tag belongs to a group companion, otherwise false. |

## Example

```lua
local isCompanionTag = IsGroupCompanionUnitTag("companionslot1")
