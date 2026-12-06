+++
title = "HasFishInBag"
api_version = "101051"
category = "General"
+++

# HasFishInBag

Checks if the specified inventory bag contains fish items.

## Signature

```lua
HasFishInBag(bagId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | Bag | The inventory bag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasFish | bool | True if the bag contains fish, otherwise false. |

## Example

```lua
if HasFishInBag(INVENTORY_BACKPACK) then
    TriggerTutorial(TUTORIAL_TRIGGER_INVENTORY_OPENED_AND_FISH_PRESENT)
end
