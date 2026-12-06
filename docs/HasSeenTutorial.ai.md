+++
title = "HasSeenTutorial"
api_version = "101051"
category = "General"
+++

# HasSeenTutorial

Checks whether the player has previously viewed the specified tutorial.

## Signature

```lua
HasSeenTutorial(tutorialId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialId | integer | The ID of the tutorial to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| seen | bool | True if the tutorial has been seen, false otherwise. |

## Example

```lua
local tutorialId = 12345
if not HasSeenTutorial(tutorialId) then
    print("Tutorial has not been seen.")
end
