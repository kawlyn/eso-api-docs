+++
title = "GetAttachedItemLink"
api_version = "101051"
category = "General"
+++

# GetAttachedItemLink

Retrieves the item link for an attachment on a specified mail.

## Signature

```lua
GetAttachedItemLink(*id64* _mailId_, *luaindex* _attachIndex_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The mail ID. |
| attachIndex | luaindex | The index of the attachment. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local itemLink = GetAttachedItemLink(mailId, 1, LINK_STYLE_DEFAULT)
