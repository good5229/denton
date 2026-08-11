// 코어
var rsMapConfig = {
    showCoreVersion: true,
    appTitle: '한국환경공단 지도서비스',
    appDomain: 'egis',
    wms: {
        wmsUrl: geoServer + '/egis/wms',
        wmsRequestOneTile: false
    },
    wfs: {
        wfsUrl: geoServer + '/wfs',
    },
    sky: {
        skyUrl: geoServer + '/egis/gwc/service/wmts',
        skyServeiceType: 'wmts'
    },
    appLogoImgId: 'appLogoImg',
    initLocationAndZoom: [36.5, 127.7, 8],
    serviceType: {
        "BaseLayer": {name: "BaseLayer"},
        "SkyLayer": {name: "SkyLayer"},
        "DroneLayer": {name: "DroneLayer"},
        "RoadviewLayer": {name: "RoadviewLayer"},
        "JujLayer": {name: "JujLayer"}, /*주제도*/
        "OverLayer": {name: "OverLayer"},
        "ThemeLayer": {name: "ThemeLayer"},
        "ShareLayer": {name: "ShareLayer"},
        "UserLayer": {name: "UserLayer"},
        "AreaLayer": {name: "AreaLayer"},
        "AnalyLayer": {name: "AnalyLayer"},
        "HighlightLayer": {name: "HighlightLayer"}, /*나의위치 및 관로등 선택했을때 하이라이트 Flash*/
        "DrawLayer": {name: "DrawLayer"}, /*측정 및 사용자의 그리기*/
        "MarkerLayer": {name: "MarkerLayer"} /*POI 풍선등*/
    },
    baseLayer: {
        "vworld": {
            "Base": "BaseLayer-vworld-Base",
            "gray": "BaseLayer-vworld-gray",
            "midnight": "BaseLayer-vworld-midnight",
            "Satellite": "BaseLayer-vworld-Satellite",
            "notile": "BaseLayer-vworld-notile"
        },
        "naver": {
            "Base": "BaseLayer-naver-Base",
            "Satellite": "BaseLayer-naver-Satellite"
        },
        "daum": {
            "Base": "BaseLayer-daum-Base",
            "Satellite": "BaseLayer-daum-Satellite"
        },
        "ngii": {"AIRPHOTO": "BaseLayer-ngii-AIRPHOTO"}
    },
    serviceUrls: {
        appDomain: '',
        getUrl: function (serviceName) {
            if (!window.location.origin) {
                window.location.origin = window.location.protocol + "//" + window.location.hostname
                    + (window.location.port ? ':' + window.location.port : '');
            }
            return window.location.origin + '/' + this.appDomain + this[serviceName].url;
        },
        "selectLayerService": {url: "/core/selectLayerService.do"},
        "printPublicSkyMap": {url: "/public/printPublicSkyMap.do"},
        "findPublicAddressList": {url: "/public/findPublicAddressList.do"},
        "createSnapshot": {url: "/public/createSnapshot.do"},
        "selectkrasPnu": {url: "/core/selectkrasPnu.do"},
        "findTojiInfo": {url: "/core/map_panelToji.html"},
    },
    elements: {
        mapToolsCtrlGroup: '.mapToolsCtrlGroup',
    }
};
var rsMapCore = new RsMapCoreLite('mainMap', rsMapConfig);
rsMapCore.setBaseMap(rsMapCore.BaseLayer.vworld.Base);
var drawTool = new RsMapDrawTool(rsMapCore.getMainMap(), null);
var isMobile = Mobile();

var townMainMap = rsMapCore.getMainMap();

// jquery ui
// var facDialog = $('.facDialog').dialog({
//     autoOpen: false,
//     title: '시설정보',
//     width: 'auto'
// });

// ol.Overlay
var jusoOverlayElement = document.getElementById('juso-search-overlay');
var jusoOverlay = new ol.Overlay({
    element: jusoOverlayElement,
    positioning: 'top-left',
    zIndex: 50,
});

jusoOverlayElement.style.display = 'block';
rsMapCore.getMainMap().addOverlay(jusoOverlay);

// bootstrap
var greetModal = new bootstrap.Modal(document.getElementById('warning-modal'), null);
var reportModal = new bootstrap.Modal(document.getElementById('report-modal'), null);

$('#facility-tab, #juso-tab').on('click', function () {
    $('.hasudo-sub').hide();
});

$('#hasudo-tab').on('click', function () {
    $('.hasudo-sub').show();
});

// 현재 주소 클릭 시 위치이동
$('#my-location').on('click', function () {
    var data = $(this).data('myLocation');
    move2Position(data);
});

// function
function Mobile() {
    return /Android|webOS|iPhone|iPad|iPod|BlackBerry|IEMobile|Opera Mini/i.test(navigator.userAgent);
}

function getWindowWidth() {
    return window.innerWidth <= 768;
}

function multipartAjax(url, formData, callback) {
    $.ajax({
        type: 'POST',
        enctype: 'multipart/form-data',
        url: url,
        data: formData,
        processData: false,
        contentType: false,
        success: function (data) {
            callback(data);
        },
        error: function (e) {
            console.log(e);
            alert('데이터 처리 중 오류가 발생했습니다.');
        }
    });
}

function mobileHide() {
    var $searchPanel = $('#search-panel');
    var $bg = $('#bg-blur');
    var $searchResult = $('.search-result-content');

    $searchPanel.hide();
    $bg.hide();
    $searchResult.hide();
}

var coodErrCount = 0;

var oriPositon;

function initLocationInfo(position) {
    var lon = position.coords.longitude;
    var lat = position.coords.latitude;
    var epsg4326 = [lon, lat];
    
    if (coodErrCount == 0) {
		oriPositon = position;
	}
    
    // 지오코더 콜백함수
    var callback = function (result, status) {
        if (status === kakao.maps.services.Status.OK) {
            // 1: 지오코딩 결과 -> 하수처리구역 정보 요청
            var title = '<span><i class="fa-solid fa-location-arrow me-2"></i>' +
                result[0].address.address_name + '</span>';

            if (result[0].road_address !== null) {
                title += '<div style="font-size: 18px;"><i class="fa-solid fa-arrow-right-arrow-left me-2"></i>' +
                    result[0].road_address.address_name + ' '
                    + (result[0].road_address.building_name) +
                    '</div>';
            }

            var transformPosition = ol.proj.transform([lon, lat], 'EPSG:4326', 'EPSG:3857');
            rsMapCore.getMainMap().getView().setCenter(transformPosition);
            rsMapCore.getMainMap().getView().setZoom(16);

            $('#my-location').html(title);
            var data = findHasudoLocationByLonLat(lon, lat);
            data.geocoder_result = result;
            data.x = lon;
            data.y = lat;

            // 2: 하수처리구역 정보 -> 우리동네하수도 기본정보 렌더링
            renderLocationInfo(data);
            // 3: 하수처리구역 정보 -> 내 위치 포인트, 하수처리구역 피쳐, 하수처리구역 정보 테이블 렌더링
            move2Position(data);
            $('#loading-content').hide();
            $('.tab-wrap').show();
        } else {
			coodErrCount++;
			if (coodErrCount == 12) {
				defaultPosition.coords.longitude = 126.64361539713923;
				defaultPosition.coords.latitude = 37.56852178462727;
				alert("위치정보를 확인할 수 없어 기본위치로 이동합니다.");
				initLocationInfo(defaultPosition);
			} else {
				setCalcuCood(oriPositon);
			}
			
		}
    };
    coord2Address(epsg4326, callback);
}

function setCalcuCood(oriPositon) {
	var modData = coodErrCount % 4;
	var intData = Math.floor(coodErrCount / 4) + 1;
	//console.log(modData, intData);
	//alert("modData = " + modData  + "intData = " + intData);
	//var calcuPosition = oriPositon;
	var calcuPosition = {
		coords: {
			longitude: 126.64361539713923,
			latitude: 37.56852178462727,
		}};
	if (modData == 1) {
		calcuPosition.coords.latitude = oriPositon.coords.latitude - (intData * 0.005);
		calcuPosition.coords.longitude = oriPositon.coords.longitude;
	} else if (modData == 2) {
		calcuPosition.coords.longitude = oriPositon.coords.longitude - (intData * 0.005);
		calcuPosition.coords.latitude = oriPositon.coords.latitude;
	} else if (modData == 3) {
		calcuPosition.coords.latitude = oriPositon.coords.latitude + (intData * 0.005);
		calcuPosition.coords.longitude = oriPositon.coords.longitude;
	} else if (modData == 0) {
		calcuPosition.coords.longitude = oriPositon.coords.longitude + (intData * 0.005);
		calcuPosition.coords.latitude = oriPositon.coords.latitude;
	}
	//alert("calcuPosition.coords.latitude = " + calcuPosition.coords.latitude +" calcuPosition.coords.longitude = " + calcuPosition.coords.longitude);
	initLocationInfo(calcuPosition);
}

function renderLocationInfo(data) {
    var isHasudoSisulCheckKey = 'bscFctNm';
    var headerName = '';
    $('#my-sido').text(data.sido);
    $('#my-gugun').text(data.gugun);

    if (data.hasOwnProperty(isHasudoSisulCheckKey)) {
        headerName = '<div id="is-hasudo-alert">현재 지번은 하수도 정비 기본계획상<br>' + data[isHasudoSisulCheckKey] + ' 하수처리구역에 포함됩니다.</div>';
        $('#my-li').html('<i class="fa-solid fa-location-crosshairs me-1"></i>' + data.bscFctNm);

        var html =
            '<div class="carousel-item info-style active">' +
                '<div>처리량</div>' +
                '<div>' + data.fctCpc.toLocaleString() + ' 톤/일</div>' +
            '</div>' +
            '<div class="info-style carousel-item">' +
                '<div>가동률</div>' +
                '<div>' + data.flwAve + ' %</div>' +
            '</div>' +
            '<div class="info-style carousel-item">' +
                '<div>총인시설여부</div>' +
                '<div>' + data.tpFctYn + ' </div>' +
            '</div>' +
                '<div class="info-style carousel-item">' +
                '<div>요금</div>' +
                '<div>' + data.avrgUntpc + ' 톤/원</div>' +
            '</div>';
        html +=
            '<div class="info-style carousel-item">' +
                '<div>보급률</div>' +
                '<div>' + data.pblswrgPopltnSuprt + ' %</div>' +
            '</div>' +
            '<div class="info-style carousel-item">' +
                '<div>하수재이용률</div>' +
                '<div>' + data.reuseRt + ' %</div>' +
            '</div>' +
                '<div class="info-style carousel-item">' +
                '<div>노후관로 비율</div>' +
                '<div>' + data.oldExtnPer + ' %</div>' +
            '</div>';
        $('.carousel-inner').html(html);

        console.log(data);

        var featureRequest = new ol.format.WFS().writeGetFeature({
            srsName: 'EPSG:3857',
            featurePrefix: 'egis',
            featureTypes: ['V_OM_MS_VW'],
            outputFormat: 'application/json',
            filter: ol.format.filter.equalTo('BSC_FCT_CD', data.bscFtcCd)
        });

        fetch(rsMapCore.rsMapConfig.wfs.wfsUrl, {
            method: 'POST',
            body: new XMLSerializer().serializeToString(featureRequest),
        })
        .then(function (response) {
            return response.json();
        })
        .then(function (json) {
            console.log(json);
            var features = new ol.format.GeoJSON().readFeatures(json);

            $('#my-li').off('click');
            console.log(data);
            var newStyle = rsMapCore.locationStyle.clone();
            newStyle.setText(new ol.style.Text({
                font: '14px Pretendard Variable',
                text: data.bscFctNm,
                offsetY: 36,
            }));

            $('#my-li').on('click', function () {
                rsMapCore.addHighlightAsFeature('Location', features, newStyle, true, true, null, 15);

                setTimeout(function () {
                    rsMapCore.addHighlightAsFeature('Location', [], newStyle, true, false, null, 15);
                }, 10_000);
            });
        });

        // $.ajax({
        //     url: rsMapCore.rsMapConfig.wfs.wfsUrl,
        //     type: 'POST',
        //     dataType: 'json',
        //     data: new XMLSerializer().serializeToString(featureRequest),
        //     success: function (res) {
        //         console.log(res);
        //     }, error: function (e) {
        //         console.log(e);
        //     }
        // })

        // rsMapCore.getWfsFeatures('V_OM_MS_VW', 'BSC_FCT_CD', "'" + data.bscFtcCd + "'", function (geometry) {
        //     // console.log('geometry', geometry);
        //     var format = new ol.format.WKT();
        //     var features = format.readFeatures(geometry, {
        //         featureProjection: 'EPSG:3857',
        //         dataProjection: 'EPSG:3857'
        //     });
        //
        //     var style = rsMapCore.defaultStyle;
        //     rsMapCore.addNuriFeaturesToNuriLayer(layerId, features, style, false);
        //
        //     $('#my-li').click(function () {
        //
        //     });
        // });
    } else {
        headerName = '<div id="is-hasudo-alert">현재 지번은 하수도 정비 기본계획 상<br>' +
            '하수처리구역에 포함되지 않습니다.</div>';
        $('#my-li').text('-');

        var html =
            '<div class="hasudo-info">' +
                '<div class=info-style>' +
                    '<div>요금</div>' +
                    // '<div>' + data.avrgUntpcYr + ' 년</div>' +
                    '<div>' + data.avrgUntpc + ' 톤/원</div>' +
                '</div>' +
                '<div class=info-style>' +
                    '<div>보급률</div>' +
                    // '<div>' + data.pblswrgPopltnSuprtYr + ' 년</div>' +
                    '<div>' + data.pblswrgPopltnSuprt + ' %</div>' +
                '</div>' +
                '<div class=info-style>' +
                    '<div>노후관로 비율</div>' +
                    // '<div>' + data.oldExtnPerYr + ' 년</div>' +
                    '<div>' + data.oldExtnPer + ' %</div>' +
                '</div>' +
            '</div>'

        $('#info-list').html(html);
    }
    $('#is-hasudo-sector').html(headerName);
}

var geocoder = new kakao.maps.services.Geocoder();

function coord2Address(epsg4326, callback) {
    var coord = new kakao.maps.LatLng(epsg4326[1], epsg4326[0]);
    geocoder.coord2Address(coord.getLng(), coord.getLat(), callback);
}

function findHasudoLocationByLonLat(lon, lat) {
    var transformPosition = ol.proj.transform([Number(lon), Number(lat)], 'EPSG:4326', 'EPSG:3857');
    var transformPoint = new ol.geom.Point(transformPosition);
    var format = new ol.format.WKT();
    var wkt = format.writeGeometry(transformPoint);
    var param = {
        wktPoint: wkt,
    }

    var answer = null;

    $.ajax({
        type: 'POST',
        url: '/egis/core/getMyLocationHasudo.do',
        contentType: 'application/json; charset=utf-8',
        dataType: 'JSON',
        data: JSON.stringify(param),
        async: false,
        timeout: 5000,
        success: function (res) {
            answer = res.rst;
        },
        error: function (e) {
            console.log(e);
        }
    });

    return answer;
}
// function end

var hasudo_status = null;

$(function () {
    var defaultPosition = {
        coords: {
            longitude: 126.64361539713923,
            latitude: 37.56852178462727,
            //longitude: 126.6417664,
			//latitude: 37.5750656,
        }
    }

    if (navigator.geolocation) {
        var error = function (err) {
            // alert('GPS 정보 접근이 제한되어 기본위치로 이동합니다.');
            initLocationInfo(defaultPosition);
        }

        navigator.geolocation.getCurrentPosition(function (position) {
            initLocationInfo(position);
        }, error);

        var urlParams = new URLSearchParams(window.location.search);
        if (urlParams.has('type') && urlParams.get('type') === 'B') {
            reportModal.show();
        } else {
            greetModal.show();
        }
    } else {
        alert('브라우저에서 GPS 정보를 제공하지 않아 기본위치로 이동합니다.');
        initLocationInfo(defaultPosition);
    }

    // $.ajax({
    //     url: 'selectReportType.do',
    //     success: function (res) {
    //         var html = '<option>신고유형이 선택되지 않았습니다.</option>';
    //         res.forEach(function (item) {
    //             html += '<option value="' + item.allCde + '">' + item.cdeNam + '</option>';
    //         });
    //         $('select[name=rpt_type]').html(html);
    //     },
    //     error: function (e) {
    //         console.log(e);
    //     }
    // });

    $.ajax({
        url: 'selectHasuCheckStatus.do',
        success: function (res) {
            hasudo_status = res;
        },
        error: function (e) {
            console.log(e);
        }
    });

    rsMapCore.getMainMap().get
});

$('#address-search-input').on('keyup', function (e) {
    if (e.keyCode === 13) {
        $('#address-search-button').trigger('click');
    }
});

$('#address-search-button').click(function () {
    var searchValue = $('#address-search-input').val();

    if (!searchValue) {
        alert('주소가 입력되지 않았습니다.');
        return false;
    }

    var apiURL = "https://dapi.kakao.com/v2/local/search/keyword.json";

    $.ajax({
        url: apiURL,
        type: 'GET',
        headers: { 'Authorization': 'KakaoAK b611299e70ec1a7c903d2cf03c30e378' },
        data: {
            query: searchValue,
        }, success: function (res) {
            var data = res.documents;

            if (data.length === 0) {
                alert('검색결과가 없습니다.');
                return;
            }

            $('#address-search-result').empty();

            data.forEach(function (r, index) {
                var html = '';
                var addressName = r.address_name;
                var placeName = r.place_name;

                html +=
                    '<div class="address-search-item" id="m_' + index + '">' +
                        addressName + ' ' + placeName + ' ' + '<i class="fa-solid fa-location-dot mx-2 theme-color fa-lg" ' +
                    '   onclick="addressSearchListEvt(this)" style="cursor: pointer;"></i>' +
                    '</div>';

                $('#address-search-result').append(html);
                $('#m_' + index).data('data', r);
            });
        }, error: function (e) {
            console.log(e);
        }
    });
});

var SELECTED_FEATURE_NAME = 'selectedAddress';

townMainMap.on('pointermove', function (evt) {
    // console.log('map', townMainMap);
    // console.log('evt', evt)
    var pixel = townMainMap.getEventPixel(evt.originalEvent);
    var hit = townMainMap.hasFeatureAtPixel(pixel);
    townMainMap.getTargetElement().style.cursor = hit ? 'pointer' : '';
});

var jusoOverlayPosition = {};

townMainMap.on('singleclick', function (evt) {
    var feature = townMainMap.forEachFeatureAtPixel(evt.pixel, function (feature) {
        return feature; // 클릭된 Feature 반환
    });

    if (feature.get('name') === SELECTED_FEATURE_NAME) {
        console.log('show')
        jusoOverlay.setPosition(jusoOverlayPosition.getCoordinates());
    }
});

function addressSearchListEvt(element) {
    var json = $(element).closest('.address-search-item').data('data');
    var x = Number(json.x), y = Number(json.y);
    var data = findHasudoLocationByLonLat(x, y);
    data['x'] = x;
    data['y'] = y;

    move2Position(data);

    if (isMobile && !$('.fold-btn .fa-chevron-up').hasClass('fa-rotate-180')) {
        $('.fold-btn').trigger('click');

    }
}

function move2Position(data) {
    $('#my-location').data('myLocation', data);

    // 1: 포인트 및 하수처리구역 렌더링
    var x = data.x;
    var y = data.y;

    var point = new ol.geom.Point([x, y]);
    var f = new ol.Feature({
        geometry: point,
        name: SELECTED_FEATURE_NAME,
    });

    var features = [];
    features.push(f);

    var style = new ol.style.Style({
        // image: new ol.style.Circle({
        //     fill: new ol.style.Fill({
        //         color: '#fff',
        //     }),
        //     radius: 10,
        //     stroke: new ol.style.Stroke({
        //         color: '#144272',
        //         width: 2
        //     }),
        //
        // }),
        text: new ol.style.Text({
            text: '📌', // Font Awesome 아이콘 코드
            fill: new ol.style.Fill({
                color: '#000'
            }),
            font: 'normal 24px Arial',
            textAlign: 'center',
            textBaseline: 'middle',
        }),
    });

    rsMapCore.addHighlightAsFeature('selectedAddressListFeatureLayer', features, style, true, true, null, 50);

    var transformPoint = point.transform('EPSG:4326', 'EPSG:3857');
    rsMapCore.getMainMap().getView().setCenter(transformPoint.getCoordinates());
    rsMapCore.getMainMap().getView().setZoom(16);

    // 2: 하수처리구역 정보 테이블 렌더링
    if (data.hasOwnProperty('fid')) {
        var fid = data.fid;
        var layerName = 'SWL_AODP_AS';
        // rsMapCore.getWfsWithFlash(layerName, 'fid', fid, true, [100, 100, 350, 100]);

        $('#td-adpNam').text(data.adpNam);

        var cpcText = data.fctCpc.toLocaleString() + ' 톤';
        var cpcId = 'cpc_' + data.bscFtcCd;
        var cpcHtml = cpcText + '<span id="' + cpcId + '" data-bs-toggle="tooltip" data-bs-placement="right" data-bs-title="일 단위" ><i class="fa-regular fa-circle-question ms-2"></i></span>';
        $('#td-fctCpc').html(cpcHtml);
        $('#' + cpcId).css('cursor', 'pointer');
        $('#' + cpcId).css('color', '#6c757d');

        $('#td-flwAve').text(data.flwAve + ' %');

        /*var bodText = data.bodAve + ' %';
        var bodId = 'bod_' + data.bscFtcCd;
        var bodHtml = bodText + '<span id="' + bodId + '" data-bs-toggle="tooltip" data-bs-placement="right" data-bs-title="계획대비 유입비율" ><i class="fa-regular fa-circle-question ms-2"></i></span>';
        $('#td-bodAve').html(bodHtml);
        $('#' + bodId).css('cursor', 'pointer');
        $('#' + bodId).css('color', '#6c757d');*/
        // 총인처리여부로 변경 23.12.19
        var bodText = data.tpFctYn;
        var bodId = 'bod_' + data.bscFtcCd;
        var bodHtml = bodText;
        $('#td-bodAve').text(bodHtml);
        //$('#' + bodId).css('cursor', 'pointer');
        //$('#' + bodId).css('color', '#6c757d');

        $('#td-avrgUntpc').text(data.avrgUntpc + ' 톤/원');
        $('#td-pblswrgPopltnSuprt').text(data.pblswrgPopltnSuprt + ' %');
        $('#td-bscFctNm').text(data.bscFctNm);

        var extnId = 'extn_' + data.bscFtcCd;
        var extnHtml = data.oldExtnPer + ' %' + '<span id="' + extnId + '" data-bs-toggle="tooltip" data-bs-placement="right" data-bs-title="20년 이상 관로" ><i class="fa-regular fa-circle-question ms-2"></i></span>';
        $('#td-oldExtnPer').html(extnHtml);
        $('#' + extnId).css('cursor', 'pointer');
        $('#' + extnId).css('color', '#6c757d');

        var toggleTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
        toggleTriggerList.forEach(function (element) {
            new bootstrap.Tooltip(element);
        });

        var title = '✅ 이 지역은 ' + data.bscFctNm + ' 하수처리구역에 포함됩니다. ' +
            '<button id="overlay-hide" class="btn btn-sm btn-outline-primary overlay-hide border-0">' +
            '<i class="fa-solid fa-xmark"></i></button>';

        $('#juso-table-title').html(title);

        document.getElementById('overlay-hide').onclick = function () {
        	// rsMapCore.clearFlashLayer('selectedAddressListFeatureLayer');
            jusoOverlay.setPosition(undefined);
        };

        $('#juso-table-title').addClass('mb-1');
        $('#juso-table-title').css('color', '#144272');
        $('#juso-search-overlay > div').css('width', '400px');
        $('#juso-table-content').show();
    } else {
        var title = '';

        if (data.hasOwnProperty('sido')) {
            var gugun = data.gugun.split(" ")[0];
            var exceptList = ['서울특별시', '대구광역시', '광주광역시', '울산광역시', '세종특별자치시', '제주특별자치도'];
            var clearList = ['부산광역시', '인천광역시', '대전광역시'];
    
            if (exceptList.includes(data.sido)) {
                title = '❌ 하수처리구역 서비스 준비 중입니다.';
            } else if (clearList.includes(data.sido)) {
                title = '❌ 이 지역은 하수처리구역에 포함되지 않습니다.';
            } else {
                for (var i = 0; i < hasudo_status.length; i++) {
                    if (hasudo_status[i].sido === data.sido && hasudo_status[i].gugun === gugun) {
                        title = hasudo_status[i].status === 'CLEAR' ?
                            '❌ 이 지역은 하수처리구역에 포함되지 않습니다.' :
                            '❌ 하수처리구역 서비스 준비 중입니다.'
                        break;
                    }
                }
            }
        } else {
            // WKT 조회 결과가 없는 경우
            title = '❌ 이 지역은 하수처리구역에 포함되지 않습니다.';
        }
        
        title += '<button id="overlay-hide" class="btn btn-sm btn-outline-primary overlay-hide border-0">' +
        '<i class="fa-solid fa-xmark"></i></button>';

        $('#juso-table-title').html(title);
        $('#juso-table-title').removeClass('mb-1');
        $('#juso-table-title').css('color', '#737373');
        $('#juso-search-overlay > div').css('width', '220px');
        $('#juso-table-content').hide();
        
        document.getElementById('overlay-hide').onclick = function () {
        	// rsMapCore.clearFlashLayer('selectedAddressListFeatureLayer');
            jusoOverlay.setPosition(undefined);
        };
    }
    jusoOverlayPosition = transformPoint;
    jusoOverlay.setPosition(transformPoint.getCoordinates());
}

$('.fold-btn').click(function () {
    var $mainPanel = $('#tabContent');
    var $subPanel = $('.hasudo-sub');
    var $chevron = $('.fold-btn > svg');

    if ($mainPanel.css('display') === 'none') {
        $mainPanel.show();
        $chevron.removeClass('fa-rotate-180');

        if($('#hasudo-tab').hasClass('active')) {
            $subPanel.show();
        }
    } else {
        $mainPanel.hide();
        $subPanel.hide();
        $chevron.addClass('fa-rotate-180');
    }
});

$('.btn-close').click(function () {
    $('#search-result-list').empty();
    mobileHide();
});

$(".tab-slider--nav li").click(function () {
    $(".tab-slider--body").hide();
    var activeTab = $(this).attr("rel");
    $("#" + activeTab).fadeIn();
    if ($(this).attr("rel") == "tab2") {
        $('.tab-slider--tabs').addClass('slide');
    } else {
        $('.tab-slider--tabs').removeClass('slide');
    }
    $(".tab-slider--nav li").removeClass("active");
    $(this).addClass("active");
});

$('.panel-fold').click(function () {
    var $searchGroupElement = $('#search-panel');
    var $caret = $searchGroupElement.find('.panel-fold svg');
    var $wrap = $searchGroupElement.find('.panel-wrap');

    $caret.toggleClass('fa-rotate-180');
    $wrap.toggle();
});
