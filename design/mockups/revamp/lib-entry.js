import gsap from 'gsap';import {ScrollTrigger} from 'gsap/ScrollTrigger';import {SplitText} from 'gsap/SplitText';
import {WebGLRenderer,Scene,OrthographicCamera,PerspectiveCamera,Mesh,PlaneGeometry,ShaderMaterial,MeshPhysicalMaterial,MeshBasicMaterial,CanvasTexture,Vector2,Vector3,Color,Group,PMREMGenerator,Raycaster,BoxGeometry,BackSide,NoBlending,LinearFilter,SRGBColorSpace} from 'three';
import {MarchingCubes} from 'three/addons/objects/MarchingCubes.js';import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
gsap.registerPlugin(ScrollTrigger,SplitText);
window.LIB={gsap,ScrollTrigger,SplitText,WebGLRenderer,Scene,OrthographicCamera,PerspectiveCamera,Mesh,PlaneGeometry,ShaderMaterial,MeshPhysicalMaterial,MeshBasicMaterial,CanvasTexture,Vector2,Vector3,Color,Group,PMREMGenerator,Raycaster,BoxGeometry,BackSide,NoBlending,LinearFilter,SRGBColorSpace,MarchingCubes,RoundedBoxGeometry};
