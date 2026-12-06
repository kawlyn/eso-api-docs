+++
title = "ClearActiveActionRequiredTutorial"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ClearActiveActionRequiredTutorial

Clears the active tutorial related to action requirements.

## Signature

```lua
ClearActiveActionRequiredTutorial()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if self.displayedTutorialIsActionRequired then
    self.displayedTutorialIsActionRequired = nil
    ClearActiveActionRequiredTutorial()
end
