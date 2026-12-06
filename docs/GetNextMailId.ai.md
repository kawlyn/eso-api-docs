+++
title = "GetNextMailId"
api_version = "101051"
category = "General"
+++

# GetNextMailId

Returns the next mail ID in the sequence after the specified ID.

## Signature

```lua
GetNextMailId(*id64:nilable* _lastMailId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastMailId | id64:nilable | The ID of the last mail processed. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextMailId | id64:nilable | The next mail ID in the sequence. |

## Example

```lua
local nextMailId = GetNextMailId(lastMailId)
