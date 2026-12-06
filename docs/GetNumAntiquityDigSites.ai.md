+++
title = "GetNumAntiquityDigSites"
api_version = "101051"
category = "General"
+++

# GetNumAntiquityDigSites

Returns the number of dig sites associated with the specified antiquity ID.

## Signature

```lua
GetNumAntiquityDigSites(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numDigSites | integer | The number of dig sites for the specified antiquity. |

## Example

```lua
local numDigSites = GetNumAntiquityDigSites(antiquityId)
