+++
title = "PrepareSkillPointAllocationRequest"
api_version = "101051"
category = "General"
+++

# PrepareSkillPointAllocationRequest

Prepares a request to allocate skill points based on the specified allocation mode and payment type.

## Signature

```lua
PrepareSkillPointAllocationRequest(*[SkillPointAllocationMode|#SkillPointAllocationMode]* _allocationMode_, *[RespecPaymentType|#RespecPaymentType]* _respecPaymentType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| allocationMode | SkillPointAllocationMode | The mode for the skill point allocation request. |
| respecPaymentType | RespecPaymentType | The type of payment to use for the respec. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
PrepareSkillPointAllocationRequest(SKILL_POINT_ALLOCATION_MODE_ADD, RESPEC_PAYMENT_TYPE_GOLD)
