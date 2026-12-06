+++
title = "RequestReadMail"
api_version = "101051"
category = "General"
+++

# RequestReadMail

Requests the server to mark a specific mail as read.

## Signature

```lua
RequestReadMail(*id64* _mailId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The ID of the mail to request reading. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [RequestReadMailResult|#RequestReadMailResult] | The result of the request. |

## Example

```lua
RequestReadMail(mailId)
