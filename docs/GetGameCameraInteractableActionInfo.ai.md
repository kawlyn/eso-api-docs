+++
title = "GetGameCameraInteractableActionInfo"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetGameCameraInteractableActionInfo

Retrieves information about the action and interaction details of the object currently targeted by the game camera.

## Signature

```lua
GetGameCameraInteractableActionInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| action | string:nilable | The action associated with the interactable object. |
| name | string:nilable | The name of the interactable object. |
| interactBlocked | bool | Indicates if the interaction is blocked. |
| isOwned | bool | Indicates if the player owns the interactable object. |
| additionalInfo | integer | Additional information regarding the interaction. |
| contextualInfo | integer:nilable | Contextual information regarding the interaction. |
| contextualLink | string:nilable | The contextual link for the interaction. |
| isCriminalInteract | bool | Indicates if the interaction is a criminal act. |

## Example

```lua
local action, interactableName, interactionBlocked, isOwned, additionalInteractInfo, context, contextLink, isCriminalInteract = GetGameCameraInteractableActionInfo()
