+++
title = "IsReadMailInfoReady"
api_version = "101051"
category = "General"
+++

# IsReadMailInfoReady

Checks if the read status information for the specified mail is ready to be accessed.

## Signature

```lua
IsReadMailInfoReady(*id64* _mailId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The unique identifier of the mail. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isReady | bool | True if the read status information is ready, false otherwise. |

## Example

```lua
local isReady = IsReadMailInfoReady(mailId)
