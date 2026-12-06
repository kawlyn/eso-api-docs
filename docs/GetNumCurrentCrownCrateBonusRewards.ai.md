+++
title = "GetNumCurrentCrownCrateBonusRewards"
api_version = "101051"
category = "General"
+++

# GetNumCurrentCrownCrateBonusRewards

Returns the number of bonus rewards currently available in the Crown Crate opening session.

## Signature

```lua
GetNumCurrentCrownCrateBonusRewards()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numBonusRewards | integer | The number of bonus rewards currently available. |

## Example

```lua
if GetNumCurrentCrownCrateBonusRewards() > 0 then
    print("Bonus rewards are available.")
else
    print("No bonus rewards are available.")
end
