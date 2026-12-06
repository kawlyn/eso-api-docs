+++
title = "SendAttributePointAllocationRequest"
api_version = "101051"
category = "General"
+++

# SendAttributePointAllocationRequest

Sends a request to the server to allocate attribute points based on the specified deltas and payment type.

## Signature

```lua
SendAttributePointAllocationRequest([RespecPaymentType|#RespecPaymentType] respecPaymentType, integer healthDelta, integer magickaDelta, integer staminaDelta)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| `respecPaymentType` | `RespecPaymentType` | None |
| `healthDelta` | `integer` | None |
| `magickaDelta` | `integer` | None |
| `staminaDelta` | `integer` | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SendAttributePointAllocationRequest(self.attributeRespecPaymentType, self.attributeControls[ATTRIBUTE_HEALTH].pointLimitedSpinner.addedPoints, self.attributeControls[ATTRIBUTE_MAGICKA].pointLimitedSpinner.addedPoints, self.attributeControls[ATTRIBUTE_STAMINA].pointLimitedSpinner.addedPoints)
