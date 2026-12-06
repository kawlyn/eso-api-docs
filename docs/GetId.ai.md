+++
title = "GetId"
api_version = "101051"
category = "General"
+++

# GetId

Returns the unique identifier associated with the object.

## Signature

```lua
GetId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| id | integer | The unique identifier of the object. |

## Example

```lua
ZO_TRIBUTE_PATRON_SELECTION_MANAGER:SelectPatron(self.patronData:GetId())
