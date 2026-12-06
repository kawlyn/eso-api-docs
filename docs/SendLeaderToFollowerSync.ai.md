+++
title = "SendLeaderToFollowerSync"
api_version = "101051"
category = "General"
+++

# SendLeaderToFollowerSync

Sends a synchronization message to followers regarding scene changes.

## Signature

```lua
SendLeaderToFollowerSync(*[SceneManagerMessageOrigin|#SceneManagerMessageOrigin]* _messageOrigin_, *[RemoteSceneSyncType|#RemoteSceneSyncType]* _syncType_, *string* _currentSceneName_, *string* _nextSceneName_, *integer* _sequenceNumber_, *bool* _currentSceneFragmentsComplete_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| messageOrigin | SceneManagerMessageOrigin | The origin of the scene manager message. |
| syncType | RemoteSceneSyncType | The type of remote scene synchronization. |
| currentSceneName | string | The name of the current scene. |
| nextSceneName | string | The name of the next scene. |
| sequenceNumber | integer | The sequence number for the synchronization. |
| currentSceneFragmentsComplete | bool | Whether the current scene fragments are complete. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local CURRENT_SCENE_IGNORED = ""
local NO_SEQUENCE_NUMBER = 0
local FRAGMENT_COMPLETE_STATE_IGNORED = false
local nextSceneName = "SomeSceneName"
SendLeaderToFollowerSync(ZO_REMOTE_SCENE_CHANGE_ORIGIN, REMOTE_SCENE_SYNC_TYPE_CHANGE_NEXT_SCENE, CURRENT_SCENE_IGNORED, nextSceneName, NO_SEQUENCE_NUMBER, FRAGMENT_COMPLETE_STATE_IGNORED)
