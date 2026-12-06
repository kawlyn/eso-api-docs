+++
title = "MakeRemoteSceneRequest"
api_version = "101051"
category = "General"
+++

# MakeRemoteSceneRequest

Requests a remote scene change by specifying the message origin, request type, and scene name.

## Signature

```lua
MakeRemoteSceneRequest(*[SceneManagerMessageOrigin|#SceneManagerMessageOrigin]* _messageOrigin_, *[RemoteSceneRequestType|#RemoteSceneRequestType]* _requestType_, *string* _sceneName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| messageOrigin | [SceneManagerMessageOrigin|#SceneManagerMessageOrigin] | The origin of the scene manager message. |
| requestType | [RemoteSceneRequestType|#RemoteSceneRequestType] | The type of remote scene request. |
| sceneName | string | The name of the scene to request. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
MakeRemoteSceneRequest(ZO_REMOTE_SCENE_CHANGE_ORIGIN, REMOTE_SCENE_REQUEST_TYPE_PUSH, sceneName)
