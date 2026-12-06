+++
title = "GetTributePatronAcquireHint"
api_version = "101051"
category = "General"
+++

# GetTributePatronAcquireHint

Returns the acquire hint string for a specific patron ID.

## Signature

```lua
GetTributePatronAcquireHint(integer patronId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| acquireHint | string | The acquire hint string for the patron. |

## Example

```lua
local hint = GetTributePatronAcquireHint(12345)
