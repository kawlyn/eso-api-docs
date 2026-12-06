+++
title = "NotifyThatFollowerFinishedFragmentTransition"
api_version = "101051"
category = "General"
+++

# NotifyThatFollowerFinishedFragmentTransition

Notifies the scene manager that a follower has finished a fragment transition.

## Signature

```lua
NotifyThatFollowerFinishedFragmentTransition(*[SceneManagerMessageOrigin|#SceneManagerMessageOrigin]* _messageOrigin_, *string* _sceneName_, *integer* _sequenceNumber_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| messageOrigin | SceneManagerMessageOrigin | The origin of the message. |
| sceneName | string | The name of the scene. |
| sequenceNumber | integer | The sequence number of the scene. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local currentSceneName = currentScene:GetName()
NotifyThatFollowerFinishedFragmentTransition(ZO_REMOTE_SCENE_CHANGE_ORIGIN, currentSceneName, currentScene:GetSequenceNumber())
