+++
title = "SendMail"
api_version = "101051"
category = "General"
+++

# SendMail

Sends a mail message to a specified recipient with a given subject and body.

## Signature

```lua
SendMail(*string* _to_, *string* _subject_, *string* _body_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| to | string | The recipient's name. |
| subject | string | The subject line of the mail. |
| body | string | The content of the mail. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SendMail("PlayerName", "Greetings", "Hello there.")
