+++
title = "RequestAbandonAntiquity"
api_version = "101051"
category = "General"
+++

# RequestAbandonAntiquity

Requests the server to abandon the specified antiquity.

## Signature

```lua
RequestAbandonAntiquity(integer antiquityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| antiquityId | integer | The ID of the antiquity to abandon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abandonResult | [AntiquityAbandonResult|#AntiquityAbandonResult] | The result of the abandon request. |

## Example

```lua
local antiquityId = 12345
RequestAbandonAntiquity(antiquityId)
