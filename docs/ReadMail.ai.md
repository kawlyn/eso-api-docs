+++
title = "ReadMail"
api_version = "101051"
category = "General"
+++

# ReadMail

Retrieves the body text of a specific mail item.

## Signature

```lua
ReadMail(mailId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The unique identifier of the mail item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| body | string | The body text of the mail item. |

## Example

```lua
local body = ReadMail(mailData.mailId)
