+++
title = "GetAttachedItemInfo"
api_version = "101051"
category = "General"
+++

# GetAttachedItemInfo

Returns information about an item attached to a mail.

## Signature

```lua
GetAttachedItemInfo(*id64* _mailId_, *luaindex* _attachIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The ID of the mail. |
| attachIndex | luaindex | The index of the attachment. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon of the item. |
| stack | integer | The stack size. |
| creatorName | string | The name of the creator. |
| sellPrice | integer | The sell price. |
| meetsUsageRequirement | bool | Whether the item meets usage requirements. |
| equipType | integer | The equip type. |
| itemStyleId | integer | The item style ID. |
| displayQuality | [ItemDisplayQuality|#ItemDisplayQuality] | The display quality. |

## Example

```lua
local mailId = 123456789
local attachIndex = 1
local icon, stack, creator, sellPrice, meetsUsageRequirement, equipType, itemStyle, displayQuality = GetAttachedItemInfo(mailId, attachIndex)
