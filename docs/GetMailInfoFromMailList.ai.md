+++
title = "GetMailInfoFromMailList"
api_version = "101051"
category = "General"
+++

# GetMailInfoFromMailList

Retrieves information about a specific mail item within a mail list, including the sender, subject, message body, and icon.

## Signature

```lua
GetMailInfoFromMailList(luaindex mailListIndex, luaindex mailIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailListIndex | luaindex | The index of the mail list containing the mail. |
| mailIndex | luaindex | The index of the specific mail item within the list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sender | string | The name of the mail sender. |
| subject | string | The subject line of the mail. |
| message | string | The body text of the mail. |
| icon | textureName | The texture name for the mail icon. |

## Example

```lua
local sender, subject, message, icon = GetMailInfoFromMailList(mailListIndex, mailIndex)
